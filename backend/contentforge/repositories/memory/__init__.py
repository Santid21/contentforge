from contentforge.repositories.memory.repository import (
    MemoryContentRepository,
)

memory_repository = MemoryContentRepository()

__all__ = [
    "memory_repository",
    "MemoryContentRepository",
]
