"""Entry point FastAPI - Calcolatore Fatture."""

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.api.routes import extract_router, calculate_router
from backend.core.config import Settings
from backend.core.exceptions import (
    CalcolatoreFattureError,
    ExtractionError,
    InvalidImageError,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Calcolatore Fatture API",
    description="API per estrazione tabelle da fatture e calcolo prezzi con IVA e margine.",
    version="0.1.0",
)

settings = Settings()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(extract_router, prefix="/api")
app.include_router(calculate_router, prefix="/api")


@app.exception_handler(InvalidImageError)
async def invalid_image_handler(_, exc: InvalidImageError) -> JSONResponse:
    """Handler per file immagine non valido."""
    logger.warning("InvalidImageError: %s", exc.message)
    return JSONResponse(
        status_code=422,
        content={"detail": exc.message, "code": exc.code},
    )


@app.exception_handler(ExtractionError)
async def extraction_error_handler(_, exc: ExtractionError) -> JSONResponse:
    """Handler per errore estrazione OCR."""
    logger.warning("ExtractionError: %s", exc.message)
    return JSONResponse(
        status_code=422,
        content={"detail": exc.message, "code": exc.code},
    )


@app.exception_handler(CalcolatoreFattureError)
async def calcolatore_error_handler(_, exc: CalcolatoreFattureError) -> JSONResponse:
    """Handler per altre eccezioni custom."""
    logger.warning("CalcolatoreFattureError: %s", exc.message)
    return JSONResponse(
        status_code=422,
        content={"detail": exc.message, "code": exc.code},
    )


@app.get("/health")
async def health() -> dict[str, str]:
    """Health check."""
    return {"status": "ok"}
