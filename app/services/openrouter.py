from openai import OpenAI

from app.core.config import settings
from app.services.openai import OpenaiProvider


class OpenRouterProvider(OpenaiProvider):
    def __init__(self, base_url: str, api_key: str):
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )


openrouter_client = OpenRouterProvider(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)
