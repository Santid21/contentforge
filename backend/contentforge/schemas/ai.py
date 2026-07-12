from pydantic import BaseModel


class GenerateRequest(BaseModel):
    """
    Solicitud para generar contenido.
    """

    provider: str

    plugin: str

    prompt: str


class GenerateResponse(BaseModel):
    """
    Respuesta de generación.
    """

    content: str
