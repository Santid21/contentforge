from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ContentResponse(BaseModel):
    id: UUID

    plugin: str

    provider: str

    prompt: str

    content: str

    created_at: datetime


class ContentFilters(BaseModel):
    page: int = 1

    size: int = 10

    plugin: str | None = None

    provider: str | None = None

    search: str | None = None

    order: str = "desc"
