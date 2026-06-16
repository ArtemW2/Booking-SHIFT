from fastapi import APIRouter, Depends, Response
from src.application.dtos import AuthResponseDTO
from src.application.dtos import LoginRequestDTO
from src.application.use_cases.auth_user import AuthenticateUserUseCase
from src.presentation.dependencies import get_auth_use_case
from src.presentation.schemas.request import LoginRequest
from src.config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login(
    request: LoginRequest,
    response: Response,
    use_case: AuthenticateUserUseCase = Depends(get_auth_use_case),
):
    app_request: LoginRequestDTO = LoginRequestDTO(username=request.username, password=request.password)

    result: AuthResponseDTO = await use_case(app_request)


    response.set_cookie(
        key="access_token",
        value=result.access_token,
        httponly=True,  
        secure=True, 
        samesite="Lax", 
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,  
        path="/", 
    )

    return {
        "message": "Вы успешно авторизованы"
    }



@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(
        key="access_token",
        path="/"  
    )
    
    return {"message": "Вы успешно вышли из системы"}