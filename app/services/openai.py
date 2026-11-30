import logging

from openai import omit
from openai.types.responses import Response

from app.services.common import AiProvider, AiRequest, NoResponseGenerated

logger = logging.getLogger(__name__)


class OpenaiProvider(AiProvider):
    def generate(self, request: AiRequest):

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
                            "schema": request.structured_output,
                            "strict": False,
                        }
                    }
                    if isinstance(request.structured_output, dict)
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
            is_structured_output=request.structured_output != None,
        )
