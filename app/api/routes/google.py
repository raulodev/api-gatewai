import logging

from fastapi import APIRouter, HTTPException
from google import genai
from google.genai import types
from pydantic import BaseModel

from app.api.routes.common import AiResponse
from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)


logger = logging.getLogger(__name__)


class GoogleAiRequest(BaseModel):
    model: str
    prompt: str
    system_instructions: str | None = None


router = APIRouter(prefix="/google", tags=["google"])


@router.post("/response", response_model=AiResponse)
def google(data: GoogleAiRequest):
    try:
        response = client.models.generate_content(
            model=data.model,
            contents=data.prompt,
            config=types.GenerateContentConfig(
                system_instruction=data.system_instructions,
            ),
        )
        return {"text": response.text}
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
