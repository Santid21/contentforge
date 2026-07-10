from sqlalchemy import select

from contentforge.database.models import GeneratedContentModel
from contentforge.database.session import SessionLocal
from contentforge.repositories.base import ContentRepository
from contentforge.schemas import GeneratedContent


class PostgresContentRepository(ContentRepository):
    """
    Repositorio PostgreSQL.
    """

    async def save(
        self,
        content: GeneratedContent,
    ) -> None:

        async with SessionLocal() as session:

            model = GeneratedContentModel(
                id=content.id,
                plugin=content.plugin,
                provider=content.provider,
                prompt=content.prompt,
                content=content.content,
                created_at=content.created_at,
            )

            session.add(model)

            await session.commit()

    async def list(
        self,
    ) -> list[GeneratedContent]:

        async with SessionLocal() as session:

            result = await session.execute(
                select(GeneratedContentModel)
            )

            rows = result.scalars().all()

            return [
                GeneratedContent.model_validate(
                    row,
                    from_attributes=True,
                )
                for row in rows
            ]

    async def get(
        self,
        content_id: str,
    ) -> GeneratedContent | None:

        async with SessionLocal() as session:

            result = await session.execute(
                select(GeneratedContentModel).where(
                    GeneratedContentModel.id == content_id
                )
            )

            row = result.scalar_one_or_none()

            if row is None:
                return None

            return GeneratedContent.model_validate(
                row,
                from_attributes=True,
            )


postgres_repository = PostgresContentRepository()