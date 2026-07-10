from fastapi import APIRouter

from contentforge.endpoints.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
)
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
):
    generated = await ai_service.generate(
    plugin_name=request.plugin,
    provider_name=request.provider,
    prompt=request.prompt,
)

    return GenerateResponse(**generated.model_dump())