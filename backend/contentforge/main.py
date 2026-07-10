from contextlib import asynccontextmanager

from fastapi import FastAPI

from contentforge.core.config import (
    PROJECT_DESCRIPTION,
    PROJECT_NAME,
    PROJECT_VERSION,
)

from contentforge.router import router

from contentforge.plugins import register_default_plugins
from contentforge.engines.ai import register_default_providers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Inicialización de la aplicación.
    """

    register_default_plugins()
    register_default_providers()

    yield


app = FastAPI(
    title=PROJECT_NAME,
    version=PROJECT_VERSION,
    description=PROJECT_DESCRIPTION,
    lifespan=lifespan,
)

app.include_router(router)