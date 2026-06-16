from uuid import uuid4
from datetime import date, time
from unittest.mock import AsyncMock, MagicMock

import pytest

from src.domain.entities.booking import Booking, BookingStatus
from src.domain.entities.room import Room
from src.domain.entities.user import User, UserRole
from src.domain.value_objects.time_slot import TimeSlot
from src.domain.value_objects.daily_slot import DailySlot
from src.application.dtos import UserInfo



@pytest.fixture
def example_user():
    return User(
        id=uuid4(),
        username="employee",
        password_hash="employee",
        role=UserRole.EMPLOYEE
    )


@pytest.fixture
def example_admin():
    return User(
        id=uuid4(),
        username="admin",
        password_hash="admin",
        role=UserRole.ADMIN
    )


@pytest.fixture
def example_user_info():
    return UserInfo(user_id=uuid4(), role=UserRole.EMPLOYEE)


@pytest.fixture
def example_admin_info():
    return UserInfo(user_id=uuid4(), role=UserRole.ADMIN)


@pytest.fixture
def example_room():
    return Room(
        id=uuid4(),
        name="Переговорная А",
        capacity=6,
        available_slots=[
            DailySlot(start_time=time(9, 0), end_time=time(11, 0)),
            DailySlot(start_time=time(13, 0), end_time=time(16, 0)),
        ]
    )


@pytest.fixture
def example_booking():
    return Booking(
        id=uuid4(),
        room_id=uuid4(),
        user_id=uuid4(),
        time_slot=TimeSlot(
            date=date(2026, 6, 15),
            start_time=time(9, 0),
            end_time=time(11, 0)
        ),
        status=BookingStatus.ACTIVE
    )


@pytest.fixture
def mock_room_repo():
    return AsyncMock()


@pytest.fixture
def mock_booking_repo():
    return AsyncMock()


@pytest.fixture
def mock_user_repo():
    return AsyncMock()


@pytest.fixture
def mock_password_service():
    return MagicMock()


@pytest.fixture
def mock_token_service():
    return MagicMock()