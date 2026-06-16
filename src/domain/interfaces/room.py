from typing import Protocol
from uuid import UUID

from src.domain.entities.room import Room


class RoomRepository(Protocol):
    async def save(self, room: Room) -> None: ...
    async def get_by_id(self, room_id: UUID) -> Room | None: ...
    async def get_all(self) -> list[Room]: ...
