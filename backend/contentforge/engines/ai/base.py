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
        """
        Genera texto.
        """
        raise NotImplementedError

    @abstractmethod
    async def summarize(
        self,
        text: str,
    ) -> str:
        """
        Resume un texto.
        """
        raise NotImplementedError

    @abstractmethod
    async def generate_title(
        self,
        text: str,
    ) -> str:
        """
        Genera un título.
        """
        raise NotImplementedError

    @abstractmethod
    async def improve_prompt(
        self,
        prompt: str,
    ) -> str:
        """
        Mejora un prompt.
        """
        raise NotImplementedError
