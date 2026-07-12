from abc import ABC
from abc import abstractmethod
from uuid import UUID

from contentforge.schemas import GeneratedContent


class ContentRepository(ABC):
    """
    Interfaz para cualquier repositorio
    de contenido.
    """

    @abstractmethod
    async def save(
        self,
        content: GeneratedContent,
    ) -> None:
        raise NotImplementedError

    @abstractmethod
    async def list(
        self,
        page: int = 1,
        size: int = 10,
        plugin: str | None = None,
        provider: str | None = None,
        search: str | None = None,
        order: str = "desc",
    ) -> list[GeneratedContent]:
        raise NotImplementedError

    @abstractmethod
    async def get(
        self,
        content_id: UUID,
    ) -> GeneratedContent | None:
        raise NotImplementedError

    @abstractmethod
    async def delete(
        self,
        content_id: UUID,
    ) -> None:
        raise NotImplementedError
