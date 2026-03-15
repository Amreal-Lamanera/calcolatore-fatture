"""Configurazione applicativa tramite variabili d'ambiente."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_BACKEND_DIR = Path(__file__).resolve().parent.parent
_ENV_FILE = _BACKEND_DIR / ".env"


class Settings(BaseSettings):
    """Impostazioni caricate da backend/.env."""

    model_config = SettingsConfigDict(
        env_file=[str(_ENV_FILE)] if _ENV_FILE.exists() else [],
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # CORS: origini consentite (comma-separated, es. http://localhost:5173)
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    # Upload: dimensione massima file in bytes (default 10 MB)
    max_upload_size: int = 10 * 1024 * 1024

    # OCR: lingua Tesseract (ita, eng, ita+eng)
    ocr_lang: str = "ita+eng"

    @property
    def cors_origins_list(self) -> list[str]:
        """Lista delle origini CORS."""
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]
