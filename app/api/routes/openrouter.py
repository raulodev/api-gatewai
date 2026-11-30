import logging

from fastapi import APIRouter, HTTPException

from app.services.common import AiRequest, AiResponse
from app.services.openrouter import openrouter_client

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/openrouter", tags=["openrouter"])


@router.post("/response", response_model=AiResponse)
def openrouter(data: AiRequest):
    try:
        return openrouter_client.generate(data)
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
