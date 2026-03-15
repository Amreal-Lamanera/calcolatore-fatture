"""Servizio calcoli: ricalcolo prezzi con IVA e margine."""

import logging
import re
from decimal import Decimal, InvalidOperation

from backend.core.exceptions import CalcolatoreFattureError

logger = logging.getLogger(__name__)

# Colonne aggiunte nella risposta
COL_NETTO = "Netto"
COL_CON_IVA = "Con IVA"
COL_CON_MARGINE = "Con margine"


def _parse_number(value: str | float | int) -> Decimal | None:
    """
    Converte valore in numero, gestendo formati comuni (virgola, punti, spazi).
    Restituisce None se non convertibile.
    """
    if value is None:
        return None
    if isinstance(value, (int, float)):
        if str(value).lower() in ("nan", "inf", "-inf"):
            return None
        return Decimal(str(value))
    s = str(value).strip()
    if not s:
        return None
    # Rimuovi spazi, sostituisci virgola con punto
    s = s.replace(" ", "").replace(",", ".")
    # Rimuovi eventuali simboli valuta alla fine
    s = re.sub(r"[\s€$£\u20ac]+$", "", s, flags=re.IGNORECASE)
    try:
        return Decimal(s)
    except (InvalidOperation, ValueError):
        return None


def calculate_table(
    headers: list[str],
    rows: list[dict[str, str]],
    columns: list[str],
    iva_percent: float,
    profit_percent: float,
) -> tuple[list[str], list[dict[str, str | float]]]:
    """
    Ricalcola tabella: per ogni riga, calcola Netto, Con IVA, Con margine
    dalle colonne selezionate.

    Le colonne selezionate vengono sommate (es. prezzo_unitario * quantità)
    per ottenere un totale riga. Su questo totale si applicano IVA e margine.

    Se una colonna contiene valori numerici, vengono usati. Se multipli,
    si sommano. Valori non numerici vengono skippati (0 per quella cella).

    Args:
        headers: Intestazioni originali
        rows: Righe come list[dict]
        columns: Nomi colonne da usare per il calcolo (devono esistere in headers)
        iva_percent: Percentuale IVA (0-100)
        profit_percent: Percentuale margine (0-100)

    Returns:
        (nuovi_headers, nuove_righe) con colonne aggiuntive
    """
    iva = Decimal(str(iva_percent)) / Decimal("100")
    profit = Decimal(str(profit_percent)) / Decimal("100")

    # Verifica che le colonne esistano
    missing = [c for c in columns if c not in headers]
    if missing:
        raise CalcolatoreFattureError(
            f"Colonne non trovate nella tabella: {missing}",
            code="INVALID_COLUMNS",
        )

    new_headers = list(headers) + [COL_NETTO, COL_CON_IVA, COL_CON_MARGINE]
    new_rows: list[dict[str, str | float]] = []

    for row in rows:
        row_total = Decimal("0")
        for col in columns:
            val = row.get(col)
            num = _parse_number(val) if val is not None else None
            if num is not None:
                row_total += num

        # Calcoli
        netto = row_total
        con_iva = netto * (Decimal("1") + iva)
        con_margine = con_iva * (Decimal("1") + profit)

        new_row: dict[str, str | float] = dict(row)
        new_row[COL_NETTO] = round(float(netto), 2)
        new_row[COL_CON_IVA] = round(float(con_iva), 2)
        new_row[COL_CON_MARGINE] = round(float(con_margine), 2)
        new_rows.append(new_row)

    return new_headers, new_rows
