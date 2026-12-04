from pydantic import BaseModel, Field
from typing import Literal


class AIChatRequest(BaseModel):
    provider: Literal["ollama", "gemini"] = "ollama"
    prompt: str = Field(..., min_length=1, max_length=4000)


class AIChatResponse(BaseModel):
    response: str
    model: str