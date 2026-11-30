import logging

from fastapi import APIRouter, HTTPException

from app.services.common import AiRequest, AiResponse
from app.services.google import googleai_client

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/google", tags=["google"])


@router.post("/response", response_model=AiResponse)
def google(data: AiRequest):
    try:
        return googleai_client.generate(data)
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
