from datetime import date
from uuid import uuid4
from src.application.dtos import RoomAvailabilityResponseDTO, RoomSlotAvailabilityDTO
from src.domain.value_objects.daily_slot import DailySlot
from src.domain.entities.booking import Booking
from src.domain.entities.room import Room
from src.domain.interfaces.booking import BookingRepository
from src.domain.interfaces.room import RoomRepository
from src.domain.value_objects.time_slot import TimeSlot


class GetRoomsAvailabilityUseCase:
    def __init__(
        self, room_repo: RoomRepository, booking_repo: BookingRepository
    ) -> None:
        self.room_repo: RoomRepository = room_repo
        self.booking_repo: BookingRepository = booking_repo

    async def __call__(self, target_date: date) -> list[RoomAvailabilityResponseDTO]:
        rooms: list[Room] = await self.room_repo.get_all()
        result = []

        for room in rooms:
            active_bookings: list[Booking] = (
                await self.booking_repo.get_active_by_room_and_date(
                    room_id=room.id, target_date=target_date
                )
            )

            available_daily_slots: list[DailySlot] = room.get_slots_for_date()

            slot_dtos = []
            for daily_slot in available_daily_slots:
                is_available = True
                slot_datetime = TimeSlot(
                    date=target_date,
                    start_time=daily_slot.start_time,
                    end_time=daily_slot.end_time,
                )

            
                temp_booking = Booking(
                    id=uuid4(),
                    room_id=room.id,
                    user_id=uuid4(),
                    time_slot=slot_datetime
                )

                for booking in active_bookings:
                    if temp_booking.overlaps_with(booking):
                        is_available = False
                        break

                slot_dtos.append(
                    RoomSlotAvailabilityDTO(
                        start_time=daily_slot.start_time,
                        end_time=daily_slot.end_time,
                        is_available=is_available,
                    )
                )

            result.append(
                RoomAvailabilityResponseDTO(
                    room_id=room.id,
                    room_name=room.name,
                    capacity=room.capacity,
                    slots=slot_dtos,
                )
            )

        return result
