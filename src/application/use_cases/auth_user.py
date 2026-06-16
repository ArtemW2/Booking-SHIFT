from src.domain.entities.user import User
from src.domain.exceptions import UserNotFoundError
from src.domain.interfaces.user import UserRepository

from src.application.services.password import PasswordService
from src.application.services.token import TokenService
from src.application.dtos import AuthResponseDTO, LoginRequestDTO


class AuthenticateUserUseCase:
    def __init__(
        self,
        user_repo: UserRepository,
        password_service: PasswordService,
        token_service: TokenService,
    ) -> None:
        self.user_repo: UserRepository = user_repo
        self.password_service: PasswordService = password_service
        self.token_service: TokenService = token_service

    async def __call__(self, request: LoginRequestDTO) -> AuthResponseDTO:
        user: User | None = await self.user_repo.get_by_username(request.username)
        if not user:
            raise UserNotFoundError("Неверный логин или пароль")

        if not self.password_service.verify(request.password, user.password_hash):
            raise UserNotFoundError("Неверный логин или пароль")

        token = self.token_service.generate_token(user.id, user.username, user.role.value)

        return AuthResponseDTO(access_token=token)
