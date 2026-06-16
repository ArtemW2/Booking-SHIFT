from datetime import date, datetime
from uuid import UUID

from src.domain.entities.booking import Booking, BookingStatus
from src.domain.interfaces.booking import BookingRepository
from src.infrastructure.mappers.booking import BookingMapper
from src.infrastructure.models.booking import BookingModel
from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession


class BookingRepositoryImpl(BookingRepository):
    def __init__(self, session: AsyncSession, mapper: BookingMapper) -> None:
        self.mapper: BookingMapper = mapper
        self.session: AsyncSession = session

    async def get_by_id(self, booking_id: UUID) -> Booking | None:
        result: BookingModel | None = await self.session.get(BookingModel, booking_id)
        return self.mapper.to_entity(result) if result else None

    async def save(self, booking: Booking) -> None:
        model: BookingModel = self.mapper.to_model(booking)
    
        existing: BookingModel | None = await self.session.get(BookingModel, booking.id)
        
        if existing:
            await self.session.merge(model)
        else:
            self.session.add(model)
    
        await self.session.commit()

    async def get_active_by_room_and_date(
        self, room_id: UUID, target_date: date
    ) -> list[Booking]:
        stmt = select(BookingModel).where(
            and_(
                BookingModel.room_id == room_id,
                BookingModel.date == target_date, 
                BookingModel.status == BookingStatus.ACTIVE.value,
            )
        )
        result = await self.session.execute(stmt)
        models = result.scalars().all()
        return [self.mapper.to_entity(m) for m in models]
