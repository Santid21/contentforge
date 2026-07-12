from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query

from contentforge.endpoints.content.schemas import (
    ContentResponse,
)
from contentforge.schemas.user import User
from contentforge.security import get_current_user
from contentforge.services.content import content_service

router = APIRouter(
    prefix="/content",
    tags=["Content"],
)


@router.get(
    "",
    response_model=list[ContentResponse],
)
async def list_content(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    plugin: str | None = None,
    provider: str | None = None,
    search: str | None = None,
    order: str = "desc",
    current_user: User = Depends(get_current_user),
):
    return await content_service.list(
        user_id=current_user.id,
        page=page,
        size=size,
        plugin=plugin,
        provider=provider,
        search=search,
        order=order,
    )


@router.get(
    "/{content_id}",
    response_model=ContentResponse,
)
async def get_content(
    content_id: UUID,
    current_user: User = Depends(get_current_user),
):
    return await content_service.get(
        content_id=content_id,
        user_id=current_user.id,
    )


@router.delete(
    "/{content_id}",
)
async def delete_content(
    content_id: UUID,
    current_user: User = Depends(get_current_user),
):
    await content_service.delete(
        content_id=content_id,
        user_id=current_user.id,
    )

    return {
        "message": "Content deleted",
    }
