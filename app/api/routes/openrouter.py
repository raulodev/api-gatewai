import logging

from fastapi import APIRouter, HTTPException

from app.api.routes.common import AiRequest, AiResponse
from app.services.openrouter import OpenRouterProvider

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/openrouter", tags=["openrouter"])


@router.post("/response", response_model=AiResponse)
def openrouter(data: AiRequest):
    try:
        return OpenRouterProvider.generate(data)
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
