from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from contentforge.core.database import database

# -------------------------------------------------
# Motor de PostgreSQL
# -------------------------------------------------

engine = create_async_engine(
    database.url,
    echo=False,
)

# -------------------------------------------------
# Session Factory
# -------------------------------------------------

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# -------------------------------------------------
# Dependency
# -------------------------------------------------


async def get_session() -> AsyncGenerator[
    AsyncSession,
    None,
]:
    """
    Devuelve una sesión de base de datos.
    """

    async with SessionLocal() as session:
        yield session
