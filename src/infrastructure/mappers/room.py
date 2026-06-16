from src.domain.entities.room import Room
from src.domain.value_objects.daily_slot import DailySlot
from src.infrastructure.models.room import RoomModel, RoomSlotModel


class RoomMapper:
    @staticmethod
    def to_entity(model: RoomModel) -> Room:
        slots: list[DailySlot] = [
            DailySlot(start_time=slot.start_time, end_time=slot.end_time)
            for slot in model.scheduled_slots
        ]
        return Room(
            id=model.id, name=model.name, capacity=model.capacity, available_slots=slots
        )

    @staticmethod
    def to_model(entity: Room) -> RoomModel:
        model = RoomModel(id=entity.id, name=entity.name, capacity=entity.capacity)
        model.scheduled_slots = [
            RoomSlotModel(
                room_id=model.id, start_time=slot.start_time, end_time=slot.end_time
            )
            for slot in entity.available_slots
        ]
        return model
