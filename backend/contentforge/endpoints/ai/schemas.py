from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class GenerateRequest(BaseModel):
    provider: str
    plugin: str
    prompt: str


class GenerateResponse(BaseModel):
    id: UUID

    plugin: str

    provider: str

    prompt: str

    content: str

    created_at: datetime
