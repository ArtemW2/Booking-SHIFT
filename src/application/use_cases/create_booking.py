from uuid import uuid4

from src.application.dtos import BookingResponseDTO, CreateBookingRequest, UserInfo
from src.domain.entities.booking import Booking
from src.domain.entities.room import Room
from src.domain.exceptions import BookingOverlapError, RoomNotFoundError
from src.domain.interfaces.booking import BookingRepository
from src.domain.interfaces.room import RoomRepository
from src.domain.value_objects.time_slot import TimeSlot


class CreateBookingUseCase:
    def __init__(
        self, room_repo: RoomRepository, booking_repo: BookingRepository
    ) -> None:
        self.room_repo: RoomRepository = room_repo
        self.booking_repo: BookingRepository = booking_repo

    async def __call__(
        self, booking_request: CreateBookingRequest, user: UserInfo
    ) -> BookingResponseDTO:
        room: Room | None = await self.room_repo.get_by_id(booking_request.room_id)
        if not room:
            raise RoomNotFoundError("Комната не найдена")

        requested_slot = TimeSlot(
            date=booking_request.booking_date,
            start_time=booking_request.start_time,
            end_time=booking_request.end_time,
        )

        room.validate_booking_for_date(booking_request.booking_date, requested_slot)

        existing_bookings: list[Booking] = (
            await self.booking_repo.get_active_by_room_and_date(
                room.id, booking_request.booking_date
            )
        )

        new_booking = Booking(
            id=uuid4(), user_id=user.user_id, room_id=room.id, time_slot=requested_slot
        )

        for booking in existing_bookings:
            if new_booking.overlaps_with(booking):
                raise BookingOverlapError("Слот уже занят")

        await self.booking_repo.save(new_booking)

        return BookingResponseDTO(
            id=new_booking.id,
            room_id=new_booking.room_id,
            user_id=new_booking.user_id,
            date=new_booking.date,
            start_time=new_booking.start_time,
            end_time=new_booking.end_time,
            status=new_booking.status.value,
        )
