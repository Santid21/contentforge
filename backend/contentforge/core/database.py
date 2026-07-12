from pydantic import computed_field

from contentforge.core.settings import settings


class DatabaseConfig:
    """
    Configuración de la conexión a PostgreSQL.
    """

    @computed_field
    @property
    def url(self) -> str:
        return (
            f"postgresql+asyncpg://"
            f"{settings.db_user}:"
            f"{settings.db_password}@"
            f"{settings.db_host}:"
            f"{settings.db_port}/"
            f"{settings.db_name}"
        )


database = DatabaseConfig()
