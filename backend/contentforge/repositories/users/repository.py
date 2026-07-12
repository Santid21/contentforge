from uuid import UUID

from sqlalchemy import select

from contentforge.database.models.user import UserModel
from contentforge.database.session import SessionLocal
from contentforge.schemas.user import User


class UserRepository:
    """
    Repositorio de usuarios.
    """

    async def create(
        self,
        email: str,
        full_name: str,
        password_hash: str,
    ) -> User:

        async with SessionLocal() as session:
            user = UserModel(
                email=email,
                full_name=full_name,
                password_hash=password_hash,
            )

            session.add(user)

            await session.commit()

            await session.refresh(user)

            return User.model_validate(
                user,
                from_attributes=True,
            )

    async def get_by_email(
        self,
        email: str,
    ) -> User | None:

        async with SessionLocal() as session:
            result = await session.execute(
                select(UserModel).where(UserModel.email == email)
            )

            row = result.scalar_one_or_none()

            if row is None:
                return None

            return User.model_validate(
                row,
                from_attributes=True,
            )

    async def get_by_id(
        self,
        user_id: UUID,
    ) -> User | None:

        async with SessionLocal() as session:
            result = await session.execute(
                select(UserModel).where(UserModel.id == user_id)
            )

            row = result.scalar_one_or_none()

            if row is None:
                return None

            return User.model_validate(
                row,
                from_attributes=True,
            )


user_repository = UserRepository()
