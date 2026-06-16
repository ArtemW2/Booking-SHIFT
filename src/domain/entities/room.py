from dataclasses import dataclass, field
from datetime import date
from uuid import UUID

from src.domain.exceptions import InvalidBookingSlotError
from src.domain.value_objects.daily_slot import DailySlot
from src.domain.value_objects.time_slot import TimeSlot


@dataclass
class Room:
    id: UUID
    name: str
    capacity: int
    available_slots: list[DailySlot] = field(default_factory=list)

    def get_slots_for_date(self) -> list[DailySlot]:
        return self.available_slots

    def validate_booking_for_date(
        self, target_date: date, requested_slot: TimeSlot
    ) -> None:
        if requested_slot.date != target_date:
            raise InvalidBookingSlotError(
                f"Дата бронирования ({requested_slot.date}) не совпадает с запрашиваемой ({target_date})"
            )

        for daily_slot in self.available_slots:
            if daily_slot.contains(requested_slot):
                return

        raise InvalidBookingSlotError(
            f"Время {requested_slot.start_time}–{requested_slot.end_time} "
            f"не является заранее заданным слотом для комнаты '{self.name}'"
        )
