"""Schema per l'endpoint calculate."""

from pydantic import BaseModel, Field


class TableInput(BaseModel):
    """Tabella in input: headers + rows."""

    headers: list[str] = Field(..., description="Intestazioni colonne")
    rows: list[dict[str, str]] = Field(
        ...,
        description="Righe come dict con chiavi=headers",
    )


class CalculateRequest(BaseModel):
    """Body della richiesta di calcolo."""

    table: TableInput = Field(..., description="Tabella estratta")
    columns: list[str] = Field(
        ...,
        min_length=1,
        description="Colonne da usare per i calcoli (es. prezzo, quantità)",
    )
    iva_percent: float = Field(
        ...,
        ge=0,
        le=100,
        description="Percentuale IVA (0-100)",
    )
    profit_percent: float = Field(
        ...,
        ge=0,
        le=100,
        description="Percentuale guadagno/margine (0-100)",
    )


class CalculateResponse(BaseModel):
    """Risposta con tabella ricalcolata."""

    headers: list[str] = Field(..., description="Intestazioni (originali + Netto, Con IVA, Con margine)")
    rows: list[dict[str, str | float]] = Field(
        ...,
        description="Righe con valori ricalcolati",
    )
