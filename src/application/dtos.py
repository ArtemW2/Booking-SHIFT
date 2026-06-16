from dataclasses import dataclass
import datetime
from uuid import UUID

from src.domain.entities.user import UserRole


@dataclass
class UserInfo:
    user_id: UUID
    role: UserRole

    @property
    def is_admin(self) -> bool:
        return self.role == UserRole.ADMIN


@dataclass
class RegisterUserRequest:
    username: str
    password: str
    role: UserRole = UserRole.EMPLOYEE

@dataclass
class UserResponseDTO:
    id: UUID
    username: str
    role: UserRole


@dataclass
class CreateBookingRequest:
    room_id: UUID
    booking_date: datetime.date
    start_time: datetime.time
    end_time: datetime.time


@dataclass
class BookingResponseDTO:
    id: UUID
    room_id: UUID
    user_id: UUID
    date: datetime.date
    start_time: datetime.time
    end_time: datetime.time
    status: str


@dataclass
class RoomSlotAvailabilityDTO:
    start_time: datetime.time
    end_time: datetime.time
    is_available: bool


@dataclass
class RoomAvailabilityResponseDTO:
    room_id: UUID
    room_name: str
    capacity: int
    slots: list[RoomSlotAvailabilityDTO]


@dataclass
class LoginRequestDTO:
    username: str
    password: str


@dataclass
class AuthResponseDTO:
    access_token: str
