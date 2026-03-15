"""Dipendenze API."""

from typing import Annotated

from fastapi import Depends

from backend.core.config import Settings


def get_settings() -> Settings:
    """Restituisce le impostazioni dell'applicazione."""
    return Settings()


SettingsDep = Annotated[Settings, Depends(get_settings)]
