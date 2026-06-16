import uuid

import pytest

from src.application.dtos import UserInfo
from src.application.use_cases.cance_booking import CancelBookingUseCase
from src.domain.entities.booking import BookingStatus
from src.domain.entities.user import UserRole
from src.domain.exceptions import BookingNotFoundError, UserAccessError


@pytest.mark.asyncio
async def test_cancel_booking_success(
    mock_booking_repo,
    example_booking,
    example_user_info
):

    example_booking.user_id = example_user_info.user_id
    
    mock_booking_repo.get_by_id.return_value = example_booking
    
    use_case = CancelBookingUseCase(mock_booking_repo)
    
    await use_case(example_booking.id, example_user_info)
    
    assert example_booking.status == BookingStatus.CANCELLED
    mock_booking_repo.save.assert_called_once()


@pytest.mark.asyncio
async def test_cancel_booking_by_admin(
    mock_booking_repo,
    example_booking
):
   
    mock_booking_repo.get_by_id.return_value = example_booking
    
    use_case = CancelBookingUseCase(mock_booking_repo)
    
    admin_info = UserInfo(user_id=uuid.uuid4(), role=UserRole.ADMIN)
    
    await use_case(example_booking.id, admin_info)
    
    assert example_booking.status == BookingStatus.CANCELLED
    mock_booking_repo.save.assert_called_once()


@pytest.mark.asyncio
async def test_cancel_booking_unauthorized(
    mock_booking_repo,
    example_booking
):
 
    mock_booking_repo.get_by_id.return_value = example_booking
    
    use_case = CancelBookingUseCase(mock_booking_repo)
    
    other_user_info = UserInfo(user_id=uuid.uuid4(), role=UserRole.EMPLOYEE)
    
    with pytest.raises(UserAccessError):
        await use_case(example_booking.id, other_user_info)


@pytest.mark.asyncio
async def test_cancel_booking_not_found(mock_booking_repo):
  
    mock_booking_repo.get_by_id.return_value = None
    
    use_case = CancelBookingUseCase(mock_booking_repo)
    
    user_info = UserInfo(user_id=uuid.uuid4(), role=UserRole.EMPLOYEE)
    
    with pytest.raises(BookingNotFoundError):
        await use_case(uuid.uuid4(), user_info)


@pytest.mark.asyncio
async def test_cancel_booking_idempotent(
    mock_booking_repo,
    example_booking,
    example_user_info
):
   
    example_booking.status = BookingStatus.CANCELLED
    example_booking.user_id = example_user_info.user_id
    
    mock_booking_repo.get_by_id.return_value = example_booking
    
    use_case = CancelBookingUseCase(mock_booking_repo)
    
    await use_case(example_booking.id, example_user_info)
    
    assert example_booking.status == BookingStatus.CANCELLED