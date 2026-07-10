
from pydantic import BaseModel


class GenerateRequest(BaseModel):
    plugin: str
    provider: str
    prompt: str


class GenerateResponse(BaseModel):
    result: str