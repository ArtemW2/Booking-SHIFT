from dataclasses import dataclass
from datetime import time

from src.domain.exceptions import InvalidTimeSlotError
from src.domain.value_objects.time_slot import TimeSlot


@dataclass(frozen=True)
class DailySlot:
    start_time: time
    end_time: time

    def __post_init__(self) -> None:
        if self.start_time >= self.end_time:
            raise InvalidTimeSlotError(
                "Время начала должно быть раньше времени окончания"
            )

    def contains(self, slot: "TimeSlot") -> bool:
        return (
            self.start_time == slot.start_time
            and self.end_time == slot.end_time
        )
