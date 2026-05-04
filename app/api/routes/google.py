from fastapi import APIRouter, HTTPException
from google import genai
from pydantic import BaseModel

from app.api.routes.common import AiResponse
from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)


class GoogleAiRequest(BaseModel):
    model: str
    prompt: str


router = APIRouter(prefix="/google", tags=["google"])


@router.post("/response", response_model=AiResponse)
def search_google(data: GoogleAiRequest):
    try:
        response = client.models.generate_content(
            model=data.model, contents=data.prompt
        )
        return {"text": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
