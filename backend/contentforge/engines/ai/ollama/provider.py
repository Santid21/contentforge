import httpx

from contentforge.core.settings import settings
from contentforge.engines.ai.base import AIProvider


class OllamaProvider(AIProvider):
    """
    Proveedor basado en Ollama.
    """

    name = "ollama"

    async def generate_text(
        self,
        prompt: str,
        system_prompt: str | None = None,
    ) -> str:

        payload = {
            "model": settings.OLLAMA_DEFAULT_MODEL,
            "prompt": prompt,
            "stream": False,
        }

        if system_prompt:
            payload["system"] = system_prompt

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.OLLAMA_URL}/api/generate",
                json=payload,
                timeout=300,
            )

        response.raise_for_status()

        return response.json()["response"]

    async def summarize(
        self,
        text: str,
    ) -> str:

        return await self.generate_text(f"Summarize the following text:\n\n{text}")

    async def generate_title(
        self,
        text: str,
    ) -> str:

        return await self.generate_text(f"Generate a title for:\n\n{text}")

    async def improve_prompt(
        self,
        prompt: str,
    ) -> str:

        return await self.generate_text(f"Improve this AI prompt:\n\n{prompt}")
