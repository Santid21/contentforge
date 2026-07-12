from uuid import UUID

from contentforge.repositories import content_repository


class ContentService:
    """
    Servicio para consultar contenido generado.
    """

    async def list(
        self,
        user_id: UUID,
        page: int = 1,
        size: int = 10,
        plugin: str | None = None,
        provider: str | None = None,
        search: str | None = None,
        order: str = "desc",
    ):
        return await content_repository.list(
            user_id=user_id,
            page=page,
            size=size,
            plugin=plugin,
            provider=provider,
            search=search,
            order=order,
        )

    async def get(
        self,
        content_id: UUID,
        user_id: UUID,
    ):
        return await content_repository.get(
            content_id,
            user_id,
        )

    async def delete(
        self,
        content_id: UUID,
        user_id: UUID,
    ):
        return await content_repository.delete(
            content_id,
            user_id,
        )


content_service = ContentService()
