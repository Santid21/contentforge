from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Clase base para cualquier proveedor de IA.
    """

    name: str = ""

    @abstractmethod
    async def generate_text(
        self,
        prompt: str,
        system_prompt: str | None = None,
    ) -> str:
        raise NotImplementedError

    @abstractmethod
    async def summarize(
        self,
        text: str,
    ) -> str:
        raise NotImplementedError

    @abstractmethod
    async def generate_title(
        self,
        text: str,
    ) -> str:
        raise NotImplementedError

    @abstractmethod
    async def improve_prompt(
        self,
        prompt: str,
    ) -> str:
        raise NotImplementedError
