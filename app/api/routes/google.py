import json
import logging

from fastapi import APIRouter, HTTPException
from google import genai
from google.genai import types

from app.api.routes.common import AiRequest, AiResponse
from app.core.config import settings

logger = logging.getLogger(__name__)


client = genai.Client(api_key=settings.GEMINI_API_KEY)


router = APIRouter(prefix="/google", tags=["google"])


@router.post("/response", response_model=AiResponse)
def google(data: AiRequest):
    try:
        response = client.models.generate_content(
            model=data.model,
            contents=data.prompt,
            config=types.GenerateContentConfig(
                system_instruction=data.system_instructions,
                response_mime_type="application/json",
                response_json_schema=data.schema,
            ),
        )

        if data.schema != None:
            return {"text": None, "json": json.loads(response.text)}

        return {"text": response.text, "json": None}
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
