import uuid
from datetime import time

from src.domain.entities.room import Room
from src.domain.interfaces.room import RoomRepository
from src.domain.value_objects.daily_slot import DailySlot


async def create_default_rooms(room_repo: RoomRepository) -> None:

    existing_rooms = await room_repo.get_all()

    if existing_rooms:
        print("Комнаты для тестирования уже были созданы")
        return

    rooms_data = [
        {
            "name": "Переговорная А",
            "capacity": 6,
            "slots": [
                DailySlot(start_time=time(9, 0), end_time=time(11, 0)),
                DailySlot(start_time=time(13, 0), end_time=time(16, 0)),
            ],
        },
        {
            "name": "Переговорная Б",
            "capacity": 10,
            "slots": [
                DailySlot(start_time=time(9, 0), end_time=time(12, 0)),
                DailySlot(start_time=time(14, 0), end_time=time(18, 0)),
            ],
        },
        {
            "name": "Конференц-зал",
            "capacity": 20,
            "slots": [
                DailySlot(start_time=time(10, 0), end_time=time(13, 0)),
                DailySlot(start_time=time(15, 0), end_time=time(18, 0)),
            ],
        },
        {
            "name": "Малая комната",
            "capacity": 4,
            "slots": [
                DailySlot(start_time=time(9, 0), end_time=time(11, 0)),
                DailySlot(start_time=time(11, 0), end_time=time(13, 0)),
                DailySlot(start_time=time(14, 0), end_time=time(16, 0)),
                DailySlot(start_time=time(16, 0), end_time=time(18, 0)),
            ],
        },
        {
            "name": "Переговорная В",
            "capacity": 8,
            "slots": [
                DailySlot(start_time=time(9, 0), end_time=time(12, 0)),
                DailySlot(start_time=time(13, 0), end_time=time(17, 0)),
            ],
        },
    ]

    for room_data in rooms_data:
        room = Room(
            id=uuid.uuid4(),
            name=room_data["name"],
            capacity=room_data["capacity"],
            available_slots=room_data["slots"],
        )
        await room_repo.save(room)

    print("Создано 5 комнат для тестирования")
