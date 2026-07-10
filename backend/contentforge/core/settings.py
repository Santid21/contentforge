from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Configuración global de ContentForge.
    """

    # -------------------------------------------------
    # Información del proyecto
    # -------------------------------------------------

    APP_NAME: str = "ContentForge"

    APP_VERSION: str = "0.1.0"

    APP_DESCRIPTION: str = (
        "AI Powered Content Automation Platform"
    )

    API_PREFIX: str = "/api"

    DEBUG: bool = True

    ENVIRONMENT: str = "development"

    # -------------------------------------------------
    # Base de datos
    # -------------------------------------------------
    db_host: str = "localhost"

    db_port: int = 5432

    db_user: str = "contentforge"

    db_password: str = "contentforge"

    db_name: str = "contentforge"


    # -------------------------------------------------
    # Redis
    # -------------------------------------------------

    REDIS_URL: str = (
        "redis://localhost:6379"
    )

    # -------------------------------------------------
    # Ollama
    # -------------------------------------------------

    OLLAMA_URL: str = (
        "http://localhost:11434"
    )

    OLLAMA_DEFAULT_MODEL: str = (
        "llama3.2:3b"
    )

    # -------------------------------------------------
    # OpenAI
    # -------------------------------------------------

    OPENAI_API_KEY: str = ""

    # -------------------------------------------------
    # Gemini
    # -------------------------------------------------

    GEMINI_API_KEY: str = ""

    # -------------------------------------------------
    # HuggingFace
    # -------------------------------------------------

    HUGGINGFACE_TOKEN: str = ""

    # -------------------------------------------------
    # Directorios
    # -------------------------------------------------

    STORAGE_PATH: str = "storage"

    ASSETS_PATH: str = "assets"

    LOGS_PATH: str = "logs"

    PROMPTS_PATH: str = "prompts"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Devuelve una única instancia de Settings.
    """
    return Settings()


settings = get_settings()

