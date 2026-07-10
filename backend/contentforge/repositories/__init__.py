from contentforge.repositories.base import ContentRepository
from contentforge.repositories.postgres import postgres_repository

content_repository = postgres_repository

__all__ = [
    "ContentRepository",
    "content_repository",
]