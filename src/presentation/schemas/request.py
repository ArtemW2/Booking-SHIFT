from datetime import date, time
from uuid import UUID
from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    username: str = Field(..., examples=["admin", "employee1", "employee2"])
    password: str = Field(..., examples=["admin", "employee1", "employee2"])


class UserCreateRequest(BaseModel):
    username: str = Field(...)
    password: str = Field(...)
    role: str = Field(..., pattern="^(employee|admin)$", examples=["employee", "admin"])


class BookingCreateRequest(BaseModel):
    room_id: UUID 
    booking_date: date = Field(..., examples=["2026-06-20"])
    start_time: time = Field(..., examples=["09:00:00"])
    end_time: time = Field(..., examples=["11:00:00"])

