from dataclasses import dataclass
from uuid import UUID
from enum import Enum

class UserRole(Enum):
    EMPLOYEE = "employee"
    ADMIN = "admin"


@dataclass(frozen=True)
class User:
    id: UUID
    username: str
    password_hash: str
    role: UserRole = UserRole.EMPLOYEE

    def is_admin(self) -> bool:
        return self.role == UserRole.ADMIN 