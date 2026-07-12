from contentforge.engines.ai.manager import ai_manager
from contentforge.engines.ai.ollama import OllamaProvider


def register_default_providers() -> None:
    """
    Registra los proveedores disponibles.
    """

    ai_manager.register(OllamaProvider())
