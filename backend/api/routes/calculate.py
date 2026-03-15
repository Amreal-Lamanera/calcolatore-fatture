"""Route per il calcolo prezzi con IVA e margine."""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends

from backend.api.deps import SettingsDep
from backend.schemas.calculate import (
    CalculateRequest,
    CalculateResponse,
)
from backend.services.calc_service import calculate_table

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/calculate", tags=["calculate"])


@router.post(
    "",
    response_model=CalculateResponse,
    summary="Calcola prezzi",
    description="Ricalcola la tabella applicando IVA e margine sulle colonne selezionate.",
)
async def calculate(
    body: CalculateRequest,
    _settings: SettingsDep,
) -> CalculateResponse:
    """Calcola Netto, Con IVA, Con margine per ogni riga."""
    logger.info(
        "Calcolo richiesto: colonne=%s, iva=%.1f%%, margine=%.1f%%",
        body.columns,
        body.iva_percent,
        body.profit_percent,
    )

    headers, rows = calculate_table(
        headers=body.table.headers,
        rows=body.table.rows,
        columns=body.columns,
        iva_percent=body.iva_percent,
        profit_percent=body.profit_percent,
    )

    return CalculateResponse(headers=headers, rows=rows)
