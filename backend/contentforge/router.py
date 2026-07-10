from fastapi import APIRouter

from contentforge.endpoints.root import router as root_router
from contentforge.endpoints.health import router as health_router
from contentforge.endpoints.ai import router as ai_router

router = APIRouter()

router.include_router(root_router)
router.include_router(health_router)
router.include_router(ai_router)