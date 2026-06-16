from dataclasses import dataclass
import datetime
from enum import Enum
from uuid import UUID

from src.domain.entities.user import UserRole
from src.domain.exceptions import UserAccessError
from src.domain.value_objects.time_slot import TimeSlot


class BookingStatus(Enum):
    ACTIVE = "active"
    CANCELLED = "cancelled"


@dataclass
class Booking:
    id: UUID
    user_id: UUID
    room_id: UUID
    time_slot: TimeSlot
    status: BookingStatus = BookingStatus.ACTIVE

    @property
    def date(self) -> datetime.date:
        return self.time_slot.date
    
    @property
    def start_time(self) -> datetime.time:
    
        return self.time_slot.start_time

    @property
    def end_time(self) -> datetime.time:
        return self.time_slot.end_time


    def overlaps_with(self, other: "Booking") -> bool:
        if (self.status == BookingStatus.CANCELLED) or (
            other.status == BookingStatus.CANCELLED
        ):
            return False
        return self.time_slot.overlaps(other.time_slot)

    def cancel(self, user_id: UUID, user_role: UserRole) -> None:
        if self.status == BookingStatus.CANCELLED:
            return

        if user_id != self.user_id and not user_role == UserRole.ADMIN:
            raise UserAccessError("Вы не можете отменить данную бронь")

        self.status = BookingStatus.CANCELLED
