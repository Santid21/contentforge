from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime
from sqlalchemy import String

from sqlalchemy.dialects.postgresql import UUID

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from contentforge.database.base import Base


class GeneratedContentModel(Base):
    """
    Modelo de contenido generado.
    """

    __tablename__ = "generated_content"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    plugin: Mapped[str] = mapped_column(
        String(50),
    )

    provider: Mapped[str] = mapped_column(
        String(50),
    )

    prompt: Mapped[str]

    content: Mapped[str]

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )