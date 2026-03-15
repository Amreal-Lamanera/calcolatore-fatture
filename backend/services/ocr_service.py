"""Servizio OCR: estrazione tabelle da immagini con img2table + Tesseract."""

import io
import logging
import re
import tempfile
from pathlib import Path

import pytesseract
from img2table.document import Image as Img2TableImage
from img2table.ocr import TesseractOCR
from PIL import Image

from backend.core.exceptions import ExtractionError, InvalidImageError

logger = logging.getLogger(__name__)

# Soglie per il fallback OCR (raggruppamento righe/colonne)
_ROW_THRESHOLD_PX = 18
_COL_THRESHOLD_PX = 25
_MIN_TABLE_COLS = 4

# Pattern per escludere righe con testo legale (art.62, obblighi, modifiche normative)
_LEGAL_ROW_PATTERNS = ("ART.62", "OBBLIGHI", "MODIFICAZIONI", "DALLA LEGGE", "LEGGE 24")

# Pattern per escludere intestazione documento (destinatario, DDT, date)
_HEADER_ROW_PATTERNS = ("DEST.", "IDEM", "DOCUMENTO", "TRASFORTO", "TRASPORT", "@")

# Pattern per escludere righe di piè di pagina (frammenti OCR)
_FOOTER_ROW_PATTERNS = ("SAGA", "ERI UO", "FATA WATE", "SONO TE")

ALLOWED_CONTENT_TYPES = {
    "image/jpeg",
    "image/jpg",
    "image/png",
    "image/webp",
}

def validate_image_file(
    content_type: str | None,
    file_size: int,
    max_size: int,
) -> None:
    """
    Valida tipo e dimensione del file immagine.
    Solleva InvalidImageError se non valido.
    """
    main_type = (content_type or "").split(";")[0].strip().lower()
    if not main_type or main_type not in ALLOWED_CONTENT_TYPES:
        raise InvalidImageError(
            f"Tipo file non supportato: {content_type or '(non specificato)'}. "
            "Supportati: image/jpeg, image/png, image/webp."
        )
    if file_size > max_size:
        max_mb = max_size / (1024 * 1024)
        raise InvalidImageError(
            f"File troppo grande ({file_size / (1024*1024):.1f} MB). "
            f"Dimensione massima: {max_mb:.0f} MB."
        )
    if file_size <= 0:
        raise InvalidImageError("File vuoto o non valido.")


def extract_table_from_image(
    image_bytes: bytes,
    ocr_lang: str = "ita+eng",
) -> tuple[list[str], list[dict[str, str]]]:
    """
    Estrae tabella da immagine usando img2table + Tesseract.

    Args:
        image_bytes: Contenuto binario dell'immagine
        ocr_lang: Lingua Tesseract (ita, eng, ita+eng)

    Returns:
        (headers, rows) - headers come lista, rows come lista di dict
        con chiavi = headers

    Raises:
        ExtractionError: se nessuna tabella viene estratta o OCR fallisce
    """
    if not image_bytes:
        raise ExtractionError("Immagine vuota.")

    suffix = ".png"
    if image_bytes[:8].hex().startswith("ffd8ff"):
        suffix = ".jpg"
    elif image_bytes[:4] == b"RIFF" and image_bytes[8:12] == b"WEBP":
        suffix = ".webp"

    with tempfile.NamedTemporaryFile(
        suffix=suffix,
        delete=False,
    ) as tmp:
        tmp.write(image_bytes)
        tmp_path = Path(tmp.name)

    try:
        ocr = TesseractOCR(lang=ocr_lang)
        img = Img2TableImage(src=str(tmp_path), detect_rotation=True)
        extracted_tables = img.extract_tables(
            ocr=ocr,
            min_confidence=0,
            borderless_tables=True,  # per tabelle senza bordi marcati (fatture italiane)
        )
    except Exception as e:
        logger.exception("Errore durante estrazione OCR: %s", e)
        raise ExtractionError(
            f"Estrazione tabella fallita: {e}. "
            "Verifica che Tesseract sia installato sul sistema."
        ) from e
    finally:
        tmp_path.unlink(missing_ok=True)

    if not extracted_tables:
        logger.info("img2table: nessuna tabella. Tentativo fallback con pytesseract.")
        return _extract_table_fallback(image_bytes, ocr_lang)

    # Prendi la prima tabella estratta
    table = extracted_tables[0]
    df = table.df

    if df is None or df.empty or len(df) < 2:
        raise ExtractionError("Tabella estratta vuota o insufficiente.")

    # La prima riga del DataFrame è tipicamente l'intestazione
    headers = [str(v).strip() if v is not None else f"Col{i}" for i, v in enumerate(df.iloc[0].tolist())]
    rows = []
    for _, row in df.iloc[1:].iterrows():
        row_dict: dict[str, str] = {}
        for i, val in enumerate(row):
            key = headers[i] if i < len(headers) else str(i)
            row_dict[key] = (
                ""
                if val is None or (isinstance(val, float) and str(val) == "nan")
                else str(val).strip()
            )
        rows.append(row_dict)

    if not headers:
        raise ExtractionError("Tabella senza intestazioni.")

    return headers, rows


def _extract_table_fallback(
    image_bytes: bytes,
    ocr_lang: str,
) -> tuple[list[str], list[dict[str, str]]]:
    """
    Fallback: usa pytesseract image_to_data per ricostruire la tabella
    dalle coordinate del testo (utile per foto senza bordi marcati).
    """
    try:
        pil_img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    except Exception as e:
        raise ExtractionError(f"Impossibile aprire l'immagine: {e}") from e

    # Preprocessing: scala solo se molto grande (evita perdita dettagli)
    w, h = pil_img.size
    if max(w, h) > 3000:
        ratio = 3000 / max(w, h)
        new_size = (int(w * ratio), int(h * ratio))
        pil_img = pil_img.resize(new_size, Image.Resampling.LANCZOS)

    tesseract_config = "--psm 6"  # blocchi uniformi
    try:
        data = pytesseract.image_to_data(
            pil_img, lang=ocr_lang, output_type="dict", config=tesseract_config
        )
    except Exception as e:
        logger.exception("Errore pytesseract fallback: %s", e)
        raise ExtractionError(
            f"OCR fallback fallito: {e}. Verifica che Tesseract sia installato."
        ) from e

    # Filtra parole vuote e a bassa confidenza
    words: list[dict] = []
    for i in range(len(data.get("text", []))):
        text = (data.get("text", [])[i] or "").strip()
        if not text:
            continue
        conf = int(data.get("conf", [0])[i] or 0)
        if conf < 0:
            continue
        words.append({
            "text": text,
            "left": int(data["left"][i]),
            "top": int(data["top"][i]),
            "width": int(data["width"][i]),
            "height": int(data["height"][i]),
            "line_num": int(data.get("line_num", [0])[i] or 0),
            "block_num": int(data.get("block_num", [0])[i] or 0),
        })

    if not words:
        raise ExtractionError(
            "Nessun testo riconosciuto nell'immagine. "
            "Verifica che l'immagine sia leggibile e che la lingua OCR sia corretta."
        )

    # Raggruppa in righe: usa (block_num, line_num) di Tesseract
    rows_raw: list[list[dict]] = []
    by_row: dict[tuple[int, int], list[dict]] = {}
    for w in words:
        key = (w.get("block_num", 0), w.get("line_num", 0))
        by_row.setdefault(key, []).append(w)
    for key in sorted(by_row.keys(), key=lambda k: (min(w["top"] for w in by_row[k]), k[0], k[1])):
        row_words = sorted(by_row[key], key=lambda x: x["left"])
        if row_words:
            rows_raw.append(row_words)
    if len(rows_raw) < 2:
        # Fallback: raggruppa per threshold su top
        words.sort(key=lambda w: (w["top"], w["left"]))
        rows_raw = []
        current_row: list[dict] = []
        prev_top = -999
        for w in words:
            if current_row and w["top"] - prev_top > _ROW_THRESHOLD_PX:
                rows_raw.append(current_row)
                current_row = []
            current_row.append(w)
            prev_top = w["top"]
        if current_row:
            rows_raw.append(current_row)

    if len(rows_raw) < 2:
        raise ExtractionError(
            "Testo riconosciuto insufficiente per formare una tabella. "
            "L'immagine potrebbe non contenere una tabella leggibile."
        )

    # Column snapping: calcola centri colonna da tutte le posizioni "left"
    all_lefts = sorted({w["left"] for row in rows_raw for w in row})
    col_centers: list[float] = []
    i = 0
    while i < len(all_lefts):
        run = [all_lefts[i]]
        j = i + 1
        while j < len(all_lefts) and all_lefts[j] - all_lefts[j - 1] <= _COL_THRESHOLD_PX:
            run.append(all_lefts[j])
            j += 1
        col_centers.append(sum(run) / len(run))
        i = j
    if not col_centers:
        col_centers = [0.0]

    def word_col_index(w: dict) -> int:
        center = w["left"] + w["width"] / 2
        best_i = 0
        best_d = abs(center - col_centers[0])
        for i, c in enumerate(col_centers):
            d = abs(center - c)
            if d < best_d:
                best_d, best_i = d, i
        return best_i

    def row_to_cells(row_words: list[dict]) -> list[str]:
        with_col = [(word_col_index(w), w) for w in row_words]
        with_col.sort(key=lambda x: (x[0], x[1]["left"]))
        cells: list[str] = []
        curr_col = -1
        curr_text: list[str] = []
        for col_idx, w in with_col:
            if col_idx != curr_col and curr_text:
                cells.append(" ".join(curr_text).strip())
                curr_text = []
            curr_col = col_idx
            curr_text.append(w["text"])
        if curr_text:
            cells.append(" ".join(curr_text).strip())
        return cells

    table_grid = [row_to_cells(r) for r in rows_raw]

    # Escludi righe non-tabella: legale, intestazione doc, piè di pagina
    def should_skip_row(row: list[str]) -> bool:
        joined = " ".join(row).upper()
        if any(p.upper() in joined for p in _LEGAL_ROW_PATTERNS):
            return True
        if any(p.upper() in joined for p in _HEADER_ROW_PATTERNS):
            return True
        if any(p.upper() in joined for p in _FOOTER_ROW_PATTERNS):
            return True
        # Escludi righe con data documento (es. 12-03-2026)
        if re.search(r"\d{1,2}[\-/]\d{1,2}[\-/]\d{2,4}", joined):
            return True
        return False

    table_grid = [r for r in table_grid if not should_skip_row(r)]

    # Pulisci artefatti OCR comuni (|, [, ], — a inizio/fine cella)
    def clean_cell(s: str) -> str:
        return (s or "").strip().strip("|[]—\t")

    table_grid = [[clean_cell(c) for c in row] for row in table_grid]

    # Filtra: righe con 4+ colonne = tabella merce
    table_rows = [r for r in table_grid if len(r) >= _MIN_TABLE_COLS]
    if len(table_rows) < 2:
        # Se non troviamo la tabella, usa tutto (comportamento precedente)
        table_rows = table_grid

    # Allinea numero colonne (pad con "")
    max_cols = max(len(r) for r in table_rows)
    for i, row in enumerate(table_rows):
        table_rows[i] = row + [""] * (max_cols - len(row))

    # Usa prima riga come header solo se sembra un intestazione (CODICE, DESCRIZIONE, ecc.)
    header_keywords = ("CODICE", "DESCRIZIONE", "QUANTITA", "QUANTITÀ", "PREZZO", "IMPORTO", "U.M.")
    first_joined = " ".join(table_rows[0]).upper()
    looks_like_header = sum(1 for k in header_keywords if k in first_joined) >= 2

    if looks_like_header:
        headers = [c.strip() or f"Col{i}" for i, c in enumerate(table_rows[0])]
        data_rows = table_rows[1:]
    else:
        headers = [f"Col{i}" for i in range(max_cols)]
        data_rows = table_rows

    rows = []
    for row in data_rows:
        row_dict = {headers[i] if i < len(headers) else str(i): (c or "").strip() for i, c in enumerate(row)}
        rows.append(row_dict)

    return headers, rows
