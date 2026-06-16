from dataclasses import dataclass
import datetime

from src.domain.exceptions import InvalidTimeSlotError

@dataclass(frozen=True)
class TimeSlot:
    date: datetime.date
    start_time: datetime.time
    end_time: datetime.time

    def __post_init__(self) -> None:
        if self.start_time >= self.end_time:
            raise InvalidTimeSlotError("Время начала должно быть строго раньше времени окончания")

    def overlaps(self, other: "TimeSlot") -> bool:
        if self.date != other.date:
            return False
        
        return self.start_time < other.end_time and self.end_time > other.start_time