import json
from abc import ABC, abstractmethod

from pydantic import BaseModel


class AiResponse(BaseModel):
    text: str | None = None
    json: dict | None = None


class AiRequest(BaseModel):
    model: str
    prompt: str
    system_instructions: str | None = None
    schema: dict | None = None
    fallback: list | None = []


class NoResponseGenerated(Exception):
    def __init__(self, msg="No response generated"):
        super().__init__(msg)


class AiProvider(ABC):
    @staticmethod
    @abstractmethod
    def generate(request: AiRequest) -> AiRequest:
        pass

    @staticmethod
    def build_response(output_text: str, structured_output: bool):
        if structured_output:
            return {"text": None, "json": json.loads(output_text)}
        return {"text": output_text, "json": None}

    @staticmethod
    def build_models(request: AiRequest) -> list[str]:
        fallback = request.fallback

        if isinstance(fallback, list):
            fallback.insert(0, request.model)

        else:
            fallback = [request.model]

        return fallback
