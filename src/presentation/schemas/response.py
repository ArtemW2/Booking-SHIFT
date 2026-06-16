import datetime
from uuid import UUID

from pydantic import BaseModel


class UserResponse(BaseModel):
    id: UUID
    username: str
    role: str



class BookingResponse(BaseModel):
    id: UUID
    room_id: UUID
    user_id: UUID
    date: datetime.date
    start_time: datetime.time
    end_time: datetime.time
    status: str


class RoomSlotAvailabilityResponse(BaseModel):
    start_time: datetime.time
    end_time: datetime.time
    is_available: bool


class RoomAvailabilityResponse(BaseModel):
    room_id: UUID
    room_name: str
    capacity: int
    slots: list[RoomSlotAvailabilityResponse]
