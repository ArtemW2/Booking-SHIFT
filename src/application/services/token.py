from typing import Protocol
from uuid import UUID

class TokenService(Protocol):
    def generate_token(self, user_id: UUID, username: str, role: str) -> str: ...