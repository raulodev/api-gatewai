from pydantic import BaseModel


class AiResponse(BaseModel):
    text: str


class AiRequest(BaseModel):
    model: str
    prompt: str
    system_instructions: str | None = None
