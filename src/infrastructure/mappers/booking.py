from src.domain.entities.booking import Booking, BookingStatus
from src.infrastructure.models.booking import BookingModel
from src.domain.value_objects.time_slot import TimeSlot

class BookingMapper:
    @staticmethod
    def to_entity(model: BookingModel) -> Booking:
        return Booking(
            id=model.id,
            room_id=model.room_id,
            user_id=model.user_id,
            time_slot=TimeSlot(
                date=model.date,
                start_time=model.start_time,
                end_time=model.end_time
            ),
            status=BookingStatus(model.status),
        )


    @staticmethod
    def to_model(entity: Booking) -> BookingModel:
        return BookingModel(
            id=entity.id,
            room_id=entity.room_id,
            user_id=entity.user_id,
            date=entity.time_slot.date,
            start_time=entity.time_slot.start_time,
            end_time=entity.time_slot.end_time,
            status=entity.status.value,
        )