import uuid
from typing import AsyncGenerator

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.domain.entities.user import User
from src.application.dtos import UserInfo
from src.application.use_cases.auth_user import AuthenticateUserUseCase
from src.application.use_cases.cance_booking import CancelBookingUseCase
from src.application.use_cases.create_booking import CreateBookingUseCase
from src.application.use_cases.create_user import RegisterUserUseCase
from src.application.use_cases.get_rooms_availablity import GetRoomsAvailabilityUseCase
from src.config import settings
from src.domain.entities.user import UserRole
from src.domain.interfaces.booking import BookingRepository
from src.domain.interfaces.room import RoomRepository
from src.domain.interfaces.user import UserRepository
from src.infrastructure.db import async_session_maker
from src.infrastructure.mappers.booking import BookingMapper
from src.infrastructure.mappers.room import RoomMapper
from src.infrastructure.mappers.user import UserMapper
from src.infrastructure.repositories.booking import BookingRepositoryImpl
from src.infrastructure.repositories.room import RoomRepositoryImpl
from src.infrastructure.repositories.user import UserRepositoryImpl
from src.infrastructure.services.passsword import BcryptPasswordService
from src.infrastructure.services.token import JWTTokenService


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session


def get_password_service() -> BcryptPasswordService:
    return BcryptPasswordService()


def get_token_service() -> JWTTokenService:
    return JWTTokenService(
        secret_key=settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
        expire_minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )


def get_user_mapper() -> UserMapper:
    return UserMapper()


def get_room_mapper() -> RoomMapper:
    return RoomMapper()


def get_booking_mapper() -> BookingMapper:
    return BookingMapper()


def get_user_repo(
    session: AsyncSession = Depends(get_db_session),
    user_mapper: UserMapper = Depends(get_user_mapper),
) -> UserRepository:
    return UserRepositoryImpl(session, user_mapper)


def get_room_repo(
    session: AsyncSession = Depends(get_db_session),
    room_mapper: RoomMapper = Depends(get_room_mapper),
) -> RoomRepository:
    return RoomRepositoryImpl(session, room_mapper)


def get_booking_repo(
    session: AsyncSession = Depends(get_db_session),
    booking_mapper: BookingMapper = Depends(get_booking_mapper),
) -> BookingRepository:
    return BookingRepositoryImpl(session, booking_mapper)


def get_register_user_use_case(
    session: AsyncSession = Depends(get_db_session),
    password_service=Depends(get_password_service),
) -> RegisterUserUseCase:
    return RegisterUserUseCase(session, password_service)


def get_create_booking_use_case(
    room_repo: RoomRepository = Depends(get_room_repo),
    booking_repo: BookingRepository = Depends(get_booking_repo),
) -> CreateBookingUseCase:
    return CreateBookingUseCase(room_repo, booking_repo)


def get_cancel_booking_use_case(
    booking_repo: BookingRepository = Depends(get_booking_repo),
) -> CancelBookingUseCase:
    return CancelBookingUseCase(booking_repo)


def get_availability_use_case(
    room_repo: RoomRepository = Depends(get_room_repo),
    booking_repo: BookingRepository = Depends(get_booking_repo),
) -> GetRoomsAvailabilityUseCase:
    return GetRoomsAvailabilityUseCase(room_repo, booking_repo)


def get_auth_use_case(
    user_repo: UserRepository = Depends(get_user_repo),
    password_service=Depends(get_password_service),
    token_service=Depends(get_token_service),
) -> AuthenticateUserUseCase:
    return AuthenticateUserUseCase(user_repo, password_service, token_service)


def get_token_from_cookie(request: Request) -> str | None:
    return request.cookies.get("access_token")


async def get_current_user(
    token_service=Depends(get_token_service),
    token=Depends(get_token_from_cookie),
    user_repo: UserRepository = Depends(get_user_repo),
) -> UserInfo:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Токен доступа не найден",
        )
    
    try:
        payload = token_service.decode(token)
        user_id = uuid.UUID(payload["sub"])
        role = UserRole(payload["role"])

        user: User | None = await user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Пользователь не найден",
            )

        return UserInfo(user_id=user_id, role=role)

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный или просроченный токен",
        )


async def get_current_admin(
    current_user: UserInfo = Depends(get_current_user),
) -> UserInfo:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Только администратор может выполнять это действие",
        )
    return current_user
