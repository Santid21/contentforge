from contentforge.repositories.base import ContentRepository
from contentforge.schemas import GeneratedContent


class MemoryContentRepository(ContentRepository):
    """
    Repositorio en memoria.
    """

    def __init__(self):
        self._storage: dict[str, GeneratedContent] = {}

    async def save(
        self,
        content: GeneratedContent,
    ) -> None:
        self._storage[str(content.id)] = content

    async def list(
        self,
    ) -> list[GeneratedContent]:
        return list(self._storage.values())

    async def get(
        self,
        content_id: str,
    ) -> GeneratedContent | None:
        return self._storage.get(content_id)
