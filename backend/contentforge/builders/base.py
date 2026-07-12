from abc import ABC, abstractmethod


class PromptBuilder(ABC):
    """
    Clase base para todos los Prompt Builders.
    """

    @abstractmethod
    def build(
        self,
        prompt: str,
    ) -> str:
        """
        Construye el prompt que será enviado al proveedor de IA.
        """
        raise NotImplementedError
