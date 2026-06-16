from fastapi import APIRouter, Depends, status
from src.presentation.schemas.request import UserCreateRequest
from src.presentation.schemas.response import UserResponse
from src.presentation.dependencies import get_current_admin, get_register_user_use_case

from src.application.use_cases.create_user import RegisterUserUseCase
from src.application.dtos import RegisterUserRequest, UserResponseDTO

from src.domain.entities.user import UserRole

router = APIRouter(prefix="/users", tags=["Users"])

@router.post(
    "", 
    response_model=UserResponse, 
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_current_admin)]
)
async def register_user(
    request: UserCreateRequest,
    use_case: RegisterUserUseCase = Depends(get_register_user_use_case)
) -> UserResponseDTO:

    app_request = RegisterUserRequest(
        username=request.username,
        password=request.password,
        role=UserRole(request.role)
    )

    result: UserResponseDTO = await use_case(app_request)
    return result
