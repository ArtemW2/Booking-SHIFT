from datetime import date
from typing import Protocol
from uuid import UUID

from src.domain.entities.booking import Booking


class BookingRepository(Protocol):
    async def get_by_id(self, booking_id: UUID) -> Booking | None: ...
    async def save(self, booking: Booking) -> None: ...
    async def get_active_by_room_and_date(
        self, room_id: UUID, target_date: date
    ) -> list[Booking]: ...
