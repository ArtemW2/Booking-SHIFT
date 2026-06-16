from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from src.domain.exceptions import DomainError
from src.infrastructure.create_default_rooms import create_default_rooms
from src.infrastructure.create_default_users import (
    create_default_admin,
    create_default_employees,
)
from src.infrastructure.db import async_session_maker
from src.infrastructure.db import engine as db_engine
from src.infrastructure.mappers.room import RoomMapper
from src.infrastructure.mappers.user import UserMapper
from src.infrastructure.models.base import Base
from src.infrastructure.repositories.room import RoomRepositoryImpl
from src.infrastructure.repositories.user import UserRepositoryImpl
from src.infrastructure.services.passsword import BcryptPasswordService
from src.presentation.handlers import (
    domain_error_handler,
    generic_exception_handler,
    validation_error_handler,
)
from src.presentation.routers import auth, bookings, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with db_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session_maker() as session:
        user_mapper = UserMapper()
        user_repo = UserRepositoryImpl(session, user_mapper)

        room_mapper = RoomMapper()
        room_repo = RoomRepositoryImpl(session, room_mapper)

        password_service = BcryptPasswordService()

        await create_default_admin(user_repo, password_service)
        await create_default_employees(user_repo, password_service)
        await create_default_rooms(room_repo)

    yield
    await db_engine.dispose()


app = FastAPI(
    title="Коворкинг: Бронирование переговорных",
    lifespan=lifespan,
)

app.add_exception_handler(DomainError, domain_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(bookings.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
