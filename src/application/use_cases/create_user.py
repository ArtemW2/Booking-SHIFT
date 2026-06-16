from uuid import uuid4
from src.domain.entities.user import User
from src.domain.interfaces.user import UserRepository
from src.domain.exceptions import UserAlreadyExistsError
from src.application.dtos import RegisterUserRequest, UserResponseDTO
from src.application.services.password import PasswordService

class RegisterUserUseCase:
    def __init__(
        self, 
        user_repo: UserRepository, 

        password_service: PasswordService
    ) -> None:
        self.user_repo: UserRepository = user_repo
        self.password_service: PasswordService = password_service

    async def __call__(self, request: RegisterUserRequest) -> UserResponseDTO:
        existing_user: User | None = await self.user_repo.get_by_username(request.username)
        if existing_user:
            raise UserAlreadyExistsError(f"Пользователь с логином '{request.username}' уже существует")

        hashed_password: str = self.password_service.hash(request.password)

        new_user = User(
            id= uuid4(),
            username=request.username,
            password_hash=hashed_password,
            role=request.role
        )

        await self.user_repo.save(new_user)

        return UserResponseDTO(
            id=new_user.id,
            username=new_user.username,
            role=new_user.role
        )