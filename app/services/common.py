import json
from abc import ABC, abstractmethod

from pydantic import BaseModel


class AiResponse(BaseModel):
    text: str | None = None
    json_data: dict | None = None


class AiRequest(BaseModel):
    model: str
    prompt: str
    system_instructions: str | None = None
    structured_output: dict | None = None
    fallback: list | None = []


class NoResponseGenerated(Exception):
    def __init__(self, msg="No response generated"):
        super().__init__(msg)


class AiProvider(ABC):
    @abstractmethod
    def generate(request: AiRequest) -> AiRequest:
        pass

    def build_response(self, output_text: str, is_structured_output: bool):
        if is_structured_output:
            return {"text": None, "json_data": json.loads(output_text)}
        return {"text": output_text, "json_data": None}

    def build_models(self, request: AiRequest) -> list[str]:
        fallback = request.fallback

        if isinstance(fallback, list):
            fallback.insert(0, request.model)

        else:
            fallback = [request.model]

        return fallback
