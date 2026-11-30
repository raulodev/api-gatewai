from openai import OpenAI

from app.core.config import settings
from app.services.openai import OpenaiProvider


class GroqProvider(OpenaiProvider):
    def __init__(self, base_url: str, api_key: str):
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
        )


groq_client = GroqProvider(
    base_url="https://api.groq.com/openai/v1",
    api_key=settings.GROQ_API_KEY,
)
