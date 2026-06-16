from uuid import UUID

from src.domain.entities.user import User
from src.domain.interfaces.user import UserRepository
from src.infrastructure.mappers.user import UserMapper
from src.infrastructure.models.user import UserModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class UserRepositoryImpl(UserRepository):
    def __init__(self, session: AsyncSession, user_mapper: UserMapper) -> None:
        self.mapper: UserMapper = user_mapper
        self.session: AsyncSession = session

    async def save(self, user: User) -> None:
        model: UserModel = UserMapper.to_model(user)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)

    async def get_by_id(self, user_id: UUID) -> User | None:
        result: UserModel | None = await self.session.get(UserModel, user_id)
        return self.mapper.to_entity(result) if result else None

    async def get_by_username(self, username: str) -> User | None:
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self.session.execute(stmt)
        model: UserModel | None = result.scalar_one_or_none()
        return self.mapper.to_entity(model) if model else None
