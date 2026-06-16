from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, status
from src.application.dtos import (
    BookingResponseDTO,
    RoomAvailabilityResponseDTO,
    UserInfo,
)
from src.application.dtos import CreateBookingRequest as AppCreateBookingRequest
from src.application.use_cases.cance_booking import CancelBookingUseCase
from src.application.use_cases.create_booking import CreateBookingUseCase
from src.application.use_cases.get_rooms_availablity import GetRoomsAvailabilityUseCase
from src.presentation.dependencies import (
    get_availability_use_case,
    get_cancel_booking_use_case,
    get_create_booking_use_case,
    get_current_user,
)
from src.presentation.schemas.request import BookingCreateRequest
from src.presentation.schemas.response import BookingResponse, RoomAvailabilityResponse

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.get("/availability", response_model=list[RoomAvailabilityResponse])
async def get_availability(
    target_date: date,
    use_case: GetRoomsAvailabilityUseCase = Depends(get_availability_use_case),
) -> list[RoomAvailabilityResponseDTO]:
    result: list[RoomAvailabilityResponseDTO] = await use_case(target_date)
    return result


@router.post("", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
async def create_booking(
    request: BookingCreateRequest,
    current_user: UserInfo = Depends(get_current_user),
    use_case: CreateBookingUseCase = Depends(get_create_booking_use_case),
) -> BookingResponseDTO:
    app_request: AppCreateBookingRequest = AppCreateBookingRequest(
        room_id=request.room_id,
        booking_date=request.booking_date,
        start_time=request.start_time,
        end_time=request.end_time,
    )

    result: BookingResponseDTO = await use_case(app_request, current_user)
    return result


@router.patch("/{booking_id}", status_code=status.HTTP_200_OK)
async def cancel_booking(
    booking_id: UUID,
    current_user: UserInfo = Depends(get_current_user),
    use_case: CancelBookingUseCase = Depends(get_cancel_booking_use_case),
) -> dict:

    await use_case(booking_id, current_user)
    
    return {"message": "Бронь отменена"}
