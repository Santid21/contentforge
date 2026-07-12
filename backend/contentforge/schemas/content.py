from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class GeneratedContent(BaseModel):
    """
    Contenido generado por ContentForge.
    """

    id: UUID

    user_id: UUID

    plugin: str

    provider: str

    prompt: str

    content: str

    created_at: datetime
