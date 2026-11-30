import logging

from openai import OpenAI, omit
from openai.types.responses import Response

from app.services.common import AiProvider, NoResponseGenerated

logger = logging.getLogger(__name__)


class OpenaiProvider(AiProvider):
    def __int__(self, base_url: str, api_key: str):
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )

    def generate(self, request):

        models = self.build_models(request)
        response: Response | None = None

        for model in models:
            try:
                response = self.client.responses.create(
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

        return self.build_response(
            output_text=response.output_text,
            structured_output=request.schema != None,
        )
