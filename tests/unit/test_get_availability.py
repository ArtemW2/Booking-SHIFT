from datetime import date, time

import pytest
from uuid import uuid4

from src.application.dtos import RoomAvailabilityResponseDTO
from src.domain.entities.booking import Booking
from src.application.use_cases.get_rooms_availablity import GetRoomsAvailabilityUseCase
from src.domain.entities.booking import BookingStatus
from src.domain.value_objects.time_slot import TimeSlot


@pytest.mark.asyncio
async def test_get_availability_empty(
    mock_room_repo,
    mock_booking_repo
):
    mock_room_repo.get_all.return_value = []
    
    use_case = GetRoomsAvailabilityUseCase(mock_room_repo, mock_booking_repo)
    
    result = await use_case(date(2026, 6, 15))
    
    assert result == []


@pytest.mark.asyncio
async def test_get_availability_all_slots_free(
    mock_room_repo,
    mock_booking_repo,
    example_room
):
    mock_room_repo.get_all.return_value = [example_room]
    mock_booking_repo.get_active_by_room_and_date.return_value = []
    
    use_case = GetRoomsAvailabilityUseCase(mock_room_repo, mock_booking_repo)
    
    result: list[RoomAvailabilityResponseDTO] = await use_case(date(2026, 6, 15))
    
    assert len(result) == 1
    assert result[0].room_id == example_room.id
    assert len(result[0].slots) == 2
    assert all(slot.is_available for slot in result[0].slots)


@pytest.mark.asyncio
async def test_get_availability_some_slots_occupied(
    mock_room_repo,
    mock_booking_repo,
    example_room
):
    occupied_booking = Booking(
        id=uuid4(),
        room_id=example_room.id,
        user_id=uuid4(),
        time_slot=TimeSlot(
            date=date(2026, 6, 15),
            start_time=time(9, 0),
            end_time=time(11, 0)
        ),
        status=BookingStatus.ACTIVE
    )
    
    mock_room_repo.get_all.return_value = [example_room]
    mock_booking_repo.get_active_by_room_and_date.return_value = [occupied_booking]
    
    use_case = GetRoomsAvailabilityUseCase(mock_room_repo, mock_booking_repo)
    
    result: list[RoomAvailabilityResponseDTO] = await use_case(date(2026, 6, 15))
    
    assert len(result) == 1
    assert len(result[0].slots) == 2
  
    assert result[0].slots[0].is_available is False
    assert result[0].slots[1].is_available is True


@pytest.mark.asyncio
async def test_get_availability_ignores_cancelled_bookings(
    mock_room_repo,
    mock_booking_repo,
    example_room
):
   
    cancelled_booking = Booking(
        id=uuid4(),
        room_id=example_room.id,
        user_id=uuid4(),
        time_slot=TimeSlot(
            date=date(2026, 6, 15),
            start_time=time(9, 0),
            end_time=time(11, 0)
        ),
        status=BookingStatus.CANCELLED
    )
    
    mock_room_repo.get_all.return_value = [example_room]
    mock_booking_repo.get_active_by_room_and_date.return_value = [cancelled_booking]
    
    use_case = GetRoomsAvailabilityUseCase(mock_room_repo, mock_booking_repo)
    
    result: list[RoomAvailabilityResponseDTO] = await use_case(date(2026, 6, 15))
    
    assert len(result) == 1
    assert all(slot.is_available for slot in result[0].slots)