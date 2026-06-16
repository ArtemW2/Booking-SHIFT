from fastapi import Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from src.domain.exceptions import (
    BookingNotFoundError,
    BookingOverlapError,
    DomainError,
    InvalidBookingSlotError,
    InvalidTimeSlotError,
    UserAccessError,
    UserAlreadyExistsError,
    UserNotFoundError,
)


async def domain_error_handler(request: Request, exc: DomainError) -> JSONResponse:
    error_mapping = {
        UserAlreadyExistsError: status.HTTP_409_CONFLICT,
        BookingOverlapError: status.HTTP_409_CONFLICT,
        InvalidBookingSlotError: status.HTTP_400_BAD_REQUEST,
        InvalidTimeSlotError: status.HTTP_400_BAD_REQUEST,
        BookingNotFoundError: status.HTTP_404_NOT_FOUND,
        UserNotFoundError: status.HTTP_401_UNAUTHORIZED,
        UserAccessError: status.HTTP_403_FORBIDDEN,
    }

    status_code = error_mapping.get(type(exc), status.HTTP_400_BAD_REQUEST)

    return JSONResponse(status_code=status_code, content={"detail": str(exc)})


async def validation_error_handler(
    request: Request, exc: RequestValidationError | ValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Ошибка валидации",
            "errors": exc.errors() if hasattr(exc, "errors") else str(exc),
        },
    )


async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Внутренняя ошибка сервера. Пожалуйста, попробуйте позже."},
    )
