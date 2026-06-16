import uuid
from datetime import datetime, timedelta, timezone

import jwt
from src.application.services.token import TokenService


class JWTTokenService(TokenService):
    def __init__(
        self, secret_key: str, algorithm: str = "HS256", expire_minutes: int = 1440
    ) -> None:
        self.secret_key: str = secret_key
        self.algorithm: str = algorithm
        self.expire_minutes: int = expire_minutes

    def generate_token(self, user_id: uuid.UUID, username: str, role: str) -> str:
        expire: datetime = datetime.now(timezone.utc) + timedelta(
            minutes=self.expire_minutes
        )
        payload = {
            "sub": str(user_id),
            "username": username,
            "role": role,
            "exp": expire,
        }
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
    
    def decode(self, token: str) -> dict:
        return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
