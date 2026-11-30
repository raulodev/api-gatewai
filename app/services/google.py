import logging

from google import genai
from google.genai import types

from app.core.config import settings
from app.services.common import AiProvider, AiRequest, NoResponseGenerated

logger = logging.getLogger(__name__)

client = genai.Client(api_key=settings.GEMINI_API_KEY)


class GoogleProvider(AiProvider):
    def __init__(self, client: genai.Client):
        self.client = client

    def generate(self, request: AiRequest):
        models = self.build_models(request)
        response: types.GenerateContentResponse | None = None

        for model in models:
            try:
                response = self.client.models.generate_content(
                    model=model,
                    contents=request.prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=request.system_instructions,
                        response_mime_type="application/json",
                        response_json_schema=request.structured_output,
                    ),
                )
                break
            except Exception:
                logger.exception("Failed create response:")
                continue

        if not response:
            raise NoResponseGenerated

        return self.build_response(
            output_text=response.text,
            is_structured_output=request.structured_output != None,
        )


googleai_client = GoogleProvider(client)
