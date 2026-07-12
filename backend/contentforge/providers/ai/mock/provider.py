from contentforge.providers.ai.base import AIProvider


class MockAIProvider(AIProvider):
    """
    Proveedor simulado para desarrollo y pruebas.
    """

    name = "mock"

    async def generate_text(
        self,
        prompt: str,
        system_prompt: str | None = None,
    ) -> str:
        return f"Generated: {prompt}"

    async def summarize(
        self,
        text: str,
    ) -> str:
        return text[:100]

    async def generate_title(
        self,
        text: str,
    ) -> str:
        return "Mock Title"

    async def improve_prompt(
        self,
        prompt: str,
    ) -> str:
        return prompt
