import uuid
from datetime import date, time

import pytest

from src.application.dtos import CreateBookingRequest
from src.application.use_cases.create_booking import CreateBookingUseCase
from src.domain.entities.booking import BookingStatus
from src.domain.exceptions import BookingOverlapError, InvalidBookingSlotError, RoomNotFoundError
from src.domain.value_objects.time_slot import TimeSlot

@pytest.mark.asyncio
async def test_create_booking_success(
    mock_room_repo,
    mock_booking_repo,
    example_room,
    example_user_info
):
    mock_room_repo.get_by_id.return_value = example_room
    mock_booking_repo.get_active_by_room_and_date.return_value = []
    
    use_case = CreateBookingUseCase(mock_room_repo, mock_booking_repo)
    
    request = CreateBookingRequest(
        room_id=example_room.id,
        booking_date=date(2026, 6, 15),
        start_time=time(9, 0),
        end_time=time(11, 0)
    )
    
    result = await use_case(request, example_user_info)
    
    assert result is not None
    assert result.room_id == example_room.id
    assert result.user_id == example_user_info.user_id
    assert result.status == BookingStatus.ACTIVE.value
    mock_booking_repo.save.assert_called_once()


@pytest.mark.asyncio
async def test_create_booking_room_not_found(
    mock_room_repo,
    mock_booking_repo,
    example_user_info
):
    mock_room_repo.get_by_id.return_value = None
    
    use_case = CreateBookingUseCase(mock_room_repo, mock_booking_repo)
    
    request = CreateBookingRequest(
        room_id=uuid.uuid4(),
        booking_date=date(2026, 6, 15),
        start_time=time(9, 0),
        end_time=time(11, 0)
    )
    
    with pytest.raises(RoomNotFoundError):
        await use_case(request, example_user_info)


@pytest.mark.asyncio
async def test_create_booking_invalid_slot(
    mock_room_repo,
    mock_booking_repo,
    example_room,
    example_user_info
):
    mock_room_repo.get_by_id.return_value = example_room
    
    use_case = CreateBookingUseCase(mock_room_repo, mock_booking_repo)
    
    request = CreateBookingRequest(
        room_id=example_room.id,
        booking_date=date(2026, 6, 15),
        start_time=time(10, 0),
        end_time=time(12, 0)
    )
    
    with pytest.raises(InvalidBookingSlotError):
        await use_case(request, example_user_info)


@pytest.mark.asyncio
async def test_create_booking_overlap(
    mock_room_repo,
    mock_booking_repo,
    example_room,
    example_user_info,
    example_booking
):
    example_booking.room_id = example_room.id
    example_booking.time_slot = TimeSlot(
        date=date(2026, 6, 15),
        start_time=time(9, 0),
        end_time=time(11, 0)
    )
    
    mock_room_repo.get_by_id.return_value = example_room
    mock_booking_repo.get_active_by_room_and_date.return_value = [example_booking]
    
    use_case = CreateBookingUseCase(mock_room_repo, mock_booking_repo)
    
    request = CreateBookingRequest(
        room_id=example_room.id,
        booking_date=date(2026, 6, 15),
        start_time=time(9, 0),
        end_time=time(11, 0)
    )
    
    with pytest.raises(BookingOverlapError):
        await use_case(request, example_user_info)


@pytest.mark.asyncio
async def test_create_booking_no_overlap_with_cancelled(
    mock_room_repo,
    mock_booking_repo,
    example_room,
    example_user_info,
    example_booking
):
    example_booking.status = BookingStatus.CANCELLED
    mock_room_repo.get_by_id.return_value = example_room
    mock_booking_repo.get_active_by_room_and_date.return_value = [example_booking]
    
    use_case = CreateBookingUseCase(mock_room_repo, mock_booking_repo)
    
    request = CreateBookingRequest(
        room_id=example_room.id,
        booking_date=date(2026, 6, 15),
        start_time=time(9, 0),
        end_time=time(11, 0)
    )
    
    result = await use_case(request, example_user_info)
    
    assert result is not None
    assert result.status == BookingStatus.ACTIVE.value