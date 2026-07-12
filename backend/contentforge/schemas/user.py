from datetime import datetime
from uuid import UUID

from pydantic import BaseModel
from pydantic import EmailStr


class User(BaseModel):
    id: UUID

    email: EmailStr

    full_name: str

    password_hash: str

    is_active: bool

    is_superuser: bool

    created_at: datetime


class UserCreate(BaseModel):
    email: EmailStr

    full_name: str

    password: str


class UserLogin(BaseModel):
    email: EmailStr

    password: str
