from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:

    def __init__(self, db_instance: AsyncSession):
        self.db = db_instance

    async def get_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.db.scalar(query)
        return result

    async def get_by_username(self, username: str) -> User | None:
        query = select(User).where(User.username == username)
        result = await self.db.scalar(query)
        return result

    async def get_user_by_uuid(self, uuid: UUID) -> User | None:
        query = select(User).where(User.id == uuid)
        result = await self.db.scalar(query)
        return result

    async def create(self, user: User) -> User:
        self.db.add(user)
        await  self.db.commit()
        await self.db.refresh(user)
        return user
