from fastapi import APIRouter

from contentforge.endpoints.root import router as root_router
from contentforge.endpoints.health import (
    router as health_router,
)
from contentforge.endpoints.ai import (
    router as ai_router,
)
from contentforge.endpoints.content import (
    router as content_router,
)
from contentforge.endpoints.auth import (
    router as auth_router,
)
from contentforge.endpoints.users import (
    router as users_router,
)

router = APIRouter()

router.include_router(root_router)
router.include_router(health_router)
router.include_router(ai_router)
router.include_router(content_router)
router.include_router(auth_router)
router.include_router(users_router)
