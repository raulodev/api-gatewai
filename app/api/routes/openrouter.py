import logging

from fastapi import APIRouter, HTTPException
from openai import OpenAI

from app.api.routes.common import AiRequest, AiResponse
from app.core.config import settings

logger = logging.getLogger(__name__)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)


router = APIRouter(prefix="/openrouter", tags=["openrouter"])


@router.post("/response", response_model=AiResponse)
def openrouter(data: AiRequest):
    try:
        response = client.responses.create(
            model=data.model, input=data.prompt, instructions=data.system_instructions
        )
        return {"text": response.output_text}
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
