import logging

from fastapi import APIRouter, HTTPException

from app.services.common import AiRequest, AiResponse
from app.services.groq import groq_client

logger = logging.getLogger(__name__)


router = APIRouter(prefix="/groq", tags=["groq"])


@router.post("/response", response_model=AiResponse)
def groq(data: AiRequest):
    try:
        return groq_client.generate(data)
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
