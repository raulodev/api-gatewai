import json
import logging

from fastapi import APIRouter, HTTPException
from openai import OpenAI, omit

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
            model=data.model,
            input=data.prompt,
            instructions=data.system_instructions,
            text={
                "format": {
                    "type": "json_schema",
                    "name": "response",
                    "schema": data.schema,
                    "strict": True,
                }
            }
            if isinstance(data.schema, dict)
            else omit,
        )

        if data.schema != None:
            return {
                "text": None,
                "json": json.loads(response.output_text),
            }

        return {"text": response.output_text, "json": None}
    except Exception as e:
        logger.exception("A error occurred:")
        raise HTTPException(status_code=500, detail=str(e))
