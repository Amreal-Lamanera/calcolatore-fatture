"""Schema per l'endpoint extract."""

from pydantic import BaseModel, Field


class ExtractResponse(BaseModel):
    """Risposta dell'estrazione tabella da immagine."""

    headers: list[str] = Field(..., description="Intestazioni delle colonne")
    rows: list[dict[str, str]] = Field(
        ...,
        description="Righe come lista di dict con chiavi=headers",
    )
