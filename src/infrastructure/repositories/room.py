from uuid import UUID

from src.domain.entities.room import Room
from src.domain.interfaces.room import RoomRepository
from src.infrastructure.mappers.room import RoomMapper
from src.infrastructure.models.room import RoomModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


class RoomRepositoryImpl(RoomRepository):
    def __init__(self, session: AsyncSession, room_mapper: RoomMapper) -> None:
        self.mapper: RoomMapper = room_mapper
        self.session: AsyncSession = session


    async def save(self, room: Room) -> None:
        model: RoomModel = RoomMapper.to_model(room)
        self.session.add(model)
        await self.session.commit()
        await self.session.refresh(model)


    async def get_by_id(self, room_id: UUID) -> Room | None:
        stmt = (
            select(RoomModel)
            .options(selectinload(RoomModel.scheduled_slots))
            .where(RoomModel.id == room_id)
        )
        result = await self.session.execute(stmt)
        model: RoomModel | None = result.scalar_one_or_none()
        return self.mapper.to_entity(model) if model else None


    async def get_all(self) -> list[Room]:
        stmt = select(RoomModel).options(selectinload(RoomModel.scheduled_slots))
        result = await self.session.execute(stmt)
        models = result.scalars().all()
        return [self.mapper.to_entity(m) for m in models]
