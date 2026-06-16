from uuid import UUID

from src.application.dtos import UserInfo
from src.domain.entities.booking import Booking
from src.domain.exceptions import BookingNotFoundError
from src.domain.interfaces.booking import BookingRepository


class CancelBookingUseCase:
    def __init__(self, booking_repo: BookingRepository) -> None:
        self.booking_repo: BookingRepository = booking_repo

    async def __call__(self, booking_id: UUID, user: UserInfo) -> None:
        booking: Booking | None = await self.booking_repo.get_by_id(booking_id)

        if not booking:
            raise BookingNotFoundError("Бронь не найдена")

        booking.cancel(user.user_id, user.role)

        await self.booking_repo.save(booking)