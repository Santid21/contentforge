from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field


class RegisterRequest(BaseModel):
    email: EmailStr

    full_name: str = Field(
        min_length=3,
        max_length=255,
    )

    password: str = Field(
        min_length=6,
        max_length=255,
    )


class RegisterResponse(BaseModel):
    id: str

    email: EmailStr

    full_name: str


class TokenResponse(BaseModel):
    access_token: str

    token_type: str = "bearer"
