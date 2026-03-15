"""Eccezioni custom per il backend."""


class CalcolatoreFattureError(Exception):
    """Base per eccezioni dell'applicazione."""

    def __init__(self, message: str, code: str = "ERROR") -> None:
        self.message = message
        self.code = code
        super().__init__(message)


class InvalidImageError(CalcolatoreFattureError):
    """File immagine non valido (tipo, dimensione, formato)."""

    def __init__(self, message: str = "File immagine non valido") -> None:
        super().__init__(message, code="INVALID_IMAGE")


class ExtractionError(CalcolatoreFattureError):
    """Errore durante l'estrazione OCR della tabella."""

    def __init__(self, message: str = "Estrazione tabella fallita") -> None:
        super().__init__(message, code="EXTRACTION_FAILED")
