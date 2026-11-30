import logging

from openai import OpenAI, omit
from openai.types.responses import Response

from app.core.config import settings
from app.services.common import AiProvider, NoResponseGenerated

logger = logging.getLogger(__name__)


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)


class OpenRouterProvider(AiProvider):
    @staticmethod
    def generate(request):

        models = OpenRouterProvider.build_models(request)
        response: Response | None = None

        for model in models:
            try:
                response = client.responses.create(
                    model=model,
                    input=request.prompt,
                    instructions=request.system_instructions,
                    text={
                        "format": {
                            "type": "json_schema",
                            "name": "response",
                            "schema": request.schema,
                            "strict": True,
                        }
                    }
                    if isinstance(request.schema, dict)
                    else omit,
                )
                break
            except Exception:
                logger.exception("Failed create response:")
                continue

        if not response:
            raise NoResponseGenerated

        return OpenRouterProvider.build_response(
            output_text=response.output_text,
            structured_output=request.schema != None,
        )
