from contentforge.endpoints.ai import router as ai_router
from contentforge.endpoints.health import router as health_router
from contentforge.endpoints.root import router as root_router

__all__ = [
    "ai_router",
    "health_router",
    "root_router",
]