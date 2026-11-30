from pydantic import BaseModel


class AiResponse(BaseModel):
    text: str | None = None
    json: dict | None = None


class AiRequest(BaseModel):
    model: str
    prompt: str
    system_instructions: str | None = None
    schema: dict | None = None
