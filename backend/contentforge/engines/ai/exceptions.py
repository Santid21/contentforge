class AIProviderError(Exception):
    """Error base del motor de IA."""


class AIProviderNotFound(AIProviderError):
    """Proveedor no encontrado."""


class AIProviderConnectionError(AIProviderError):
    """Error de conexión con el proveedor."""
