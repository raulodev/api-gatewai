import logging

from google import genai
from google.genai import types

from app.core.config import settings
from app.services.common import AiProvider, NoResponseGenerated

logger = logging.getLogger(__name__)

client = genai.Client(api_key=settings.GEMINI_API_KEY)


class GoogleProvider(AiProvider):
    @staticmethod
    def generate(request):

        models = GoogleProvider.build_models(request)
        response: types.GenerateContentResponse | None = None

        for model in models:
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=request.prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=request.system_instructions,
                        response_mime_type="application/json",
                        response_json_schema=request.schema,
                    ),
                )
                break
            except Exception:
                logger.exception("Failed create response:")
                continue

        if not response:
            raise NoResponseGenerated

        return GoogleProvider.build_response(
            output_text=response.text,
            structured_output=request.schema != None,
        )
