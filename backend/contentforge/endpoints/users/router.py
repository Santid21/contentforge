from fastapi import APIRouter
from fastapi import Depends

from contentforge.schemas.user import User
from contentforge.security import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=User,
)
async def me(
    current_user: User = Depends(
        get_current_user,
    ),
):
    return current_user
