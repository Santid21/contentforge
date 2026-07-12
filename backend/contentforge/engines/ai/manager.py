from contentforge.engines.ai.base import AIProvider
from contentforge.engines.ai.exceptions import AIProviderNotFound


class AIManager:
    """
    Gestiona los proveedores de IA.
    """

    def __init__(self):
        self.providers: dict[str, AIProvider] = {}

    def register(
        self,
        provider: AIProvider,
    ) -> None:

        self.providers[provider.name] = provider

    def get(
        self,
        name: str,
    ) -> AIProvider:

        provider = self.providers.get(name)

        if provider is None:
            raise AIProviderNotFound(f"Provider '{name}' not found.")

        return provider

    def available(self) -> list[str]:
        return list(self.providers.keys())


ai_manager = AIManager()
