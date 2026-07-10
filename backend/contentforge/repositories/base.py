from abc import ABC
from abc import abstractmethod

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
    async def list(self) -> list[GeneratedContent]:
        raise NotImplementedError

    @abstractmethod
    async def get(
        self,
        content_id: str,
    ) -> GeneratedContent | None:
        raise NotImplementedError