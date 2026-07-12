from uuid import UUID

from contentforge.repositories import user_repository
from contentforge.security.jwt import create_access_token
from contentforge.security.password import (
    hash_password,
    verify_password,
)


class UserService:
    """
    Servicio de usuarios.
    """

    async def register(
        self,
        email: str,
        full_name: str,
        password: str,
    ):
        existing = await user_repository.get_by_email(
            email,
        )

        if existing is not None:
            raise ValueError("Email already registered.")

        return await user_repository.create(
            email=email,
            full_name=full_name,
            password_hash=hash_password(
                password,
            ),
        )

    async def login(
        self,
        email: str,
        password: str,
    ) -> str:

        user = await user_repository.get_by_email(
            email,
        )

        if user is None:
            raise ValueError("Invalid credentials.")

        if not verify_password(
            password,
            user.password_hash,
        ):
            raise ValueError("Invalid credentials.")

        return create_access_token(
            {
                "sub": str(user.id),
            }
        )

    async def get_by_email(
        self,
        email: str,
    ):
        return await user_repository.get_by_email(
            email,
        )

    async def get_by_id(
        self,
        user_id: UUID,
    ):
        return await user_repository.get_by_id(
            user_id,
        )


user_service = UserService()
