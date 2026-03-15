"""Route per l'estrazione tabella da immagine."""

import logging
from typing import Annotated

from fastapi import APIRouter, File, UploadFile, Depends

from backend.api.deps import SettingsDep
from backend.core.exceptions import InvalidImageError
from backend.schemas.extract import ExtractResponse
from backend.services.ocr_service import extract_table_from_image, validate_image_file

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/extract", tags=["extract"])


@router.post(
    "",
    response_model=ExtractResponse,
    summary="Estrai tabella da immagine",
    description="Carica un'immagine di una fattura e ricevi la tabella estratta (headers + rows) tramite OCR.",
)
async def extract(
    file: Annotated[UploadFile, File(description="Immagine della fattura (JPEG, PNG, WebP, max 10 MB)")],
    settings: SettingsDep,
) -> ExtractResponse:
    """Estrae tabella da immagine usando img2table + Tesseract."""
    logger.info("Upload ricevuto: %s, tipo: %s", file.filename, file.content_type)

    content = await file.read()

    validate_image_file(
        content_type=file.content_type or "",
        file_size=len(content),
        max_size=settings.max_upload_size,
    )

    headers, rows = extract_table_from_image(
        image_bytes=content,
        ocr_lang=settings.ocr_lang,
    )

    logger.info("Tabella estratta: %d colonne, %d righe", len(headers), len(rows))
    return ExtractResponse(headers=headers, rows=rows)
