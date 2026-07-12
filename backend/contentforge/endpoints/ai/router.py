from fastapi import APIRouter
from fastapi import Depends

from contentforge.endpoints.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
)
from contentforge.schemas.user import User
from contentforge.security import get_current_user
from contentforge.services.ai.service import ai_service

router = APIRouter(
    prefix="/ai",
    tags=["AI"],
)


@router.post(
    "/generate",
    response_model=GenerateResponse,
)
async def generate(
    request: GenerateRequest,
    current_user: User = Depends(
        get_current_user,
    ),
):
    generated = await ai_service.generate(
        plugin_name=request.plugin,
        provider_name=request.provider,
        prompt=request.prompt,
        user_id=current_user.id,
    )

    return GenerateResponse(
        **generated.model_dump(),
    )
