from uuid import UUID

from sqlalchemy import delete
from sqlalchemy import or_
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
                user_id=content.user_id,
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
        user_id: UUID,
        page: int = 1,
        size: int = 10,
        plugin: str | None = None,
        provider: str | None = None,
        search: str | None = None,
        order: str = "desc",
    ) -> list[GeneratedContent]:

        async with SessionLocal() as session:
            query = select(
                GeneratedContentModel,
            ).where(
                GeneratedContentModel.user_id == user_id,
            )

            if plugin:
                query = query.where(GeneratedContentModel.plugin == plugin)

            if provider:
                query = query.where(GeneratedContentModel.provider == provider)

            if search:
                query = query.where(
                    or_(
                        GeneratedContentModel.prompt.ilike(f"%{search}%"),
                        GeneratedContentModel.content.ilike(f"%{search}%"),
                    )
                )

            if order.lower() == "asc":
                query = query.order_by(GeneratedContentModel.created_at.asc())
            else:
                query = query.order_by(GeneratedContentModel.created_at.desc())

            query = query.offset((page - 1) * size).limit(size)

            result = await session.execute(query)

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
        content_id: UUID,
        user_id: UUID,
    ) -> GeneratedContent | None:

        async with SessionLocal() as session:
            result = await session.execute(
                select(
                    GeneratedContentModel,
                ).where(
                    GeneratedContentModel.id == content_id,
                    GeneratedContentModel.user_id == user_id,
                )
            )

            row = result.scalar_one_or_none()

            if row is None:
                return None

            return GeneratedContent.model_validate(
                row,
                from_attributes=True,
            )

    async def delete(
        self,
        content_id: UUID,
        user_id: UUID,
    ) -> None:

        async with SessionLocal() as session:
            await session.execute(
                delete(
                    GeneratedContentModel,
                ).where(
                    GeneratedContentModel.id == content_id,
                    GeneratedContentModel.user_id == user_id,
                )
            )

            await session.commit()


postgres_repository = PostgresContentRepository()
