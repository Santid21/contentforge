from abc import ABC, abstractmethod

from contentforge.engines.ai.base import AIProvider


class Plugin(ABC):
    """
    Clase base para todos los plugins.
    """

    name: str = ""

    @abstractmethod
    async def build_prompt(
        self,
        prompt: str,
    ) -> str:
        """
        Construye el prompt.
        """
        raise NotImplementedError

    async def generate(
        self,
        provider: AIProvider,
        prompt: str,
    ) -> str:
        """
        Construye el prompt y lo envía
        al proveedor de IA.
        """

        final_prompt = await self.build_prompt(prompt)

        return await provider.generate_text(
            prompt=final_prompt,
        )
