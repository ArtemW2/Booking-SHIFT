import pytest

from src.application.dtos import LoginRequestDTO
from src.application.use_cases.auth_user import AuthenticateUserUseCase
from src.domain.exceptions import UserNotFoundError


@pytest.mark.asyncio
async def test_authenticate_success(
    mock_user_repo,
    mock_password_service,
    mock_token_service,
    example_user
):

    mock_user_repo.get_by_username.return_value = example_user
    mock_password_service.verify.return_value = True
    mock_token_service.generate_token.return_value = "token"
    
    use_case = AuthenticateUserUseCase(
        mock_user_repo, mock_password_service, mock_token_service
    )
    
    request = LoginRequestDTO(username="employee", password="password")
    
    result = await use_case(request)
    
    assert result.access_token == "token"


@pytest.mark.asyncio
async def test_authenticate_user_not_found(
    mock_user_repo,
    mock_password_service,
    mock_token_service
):
    mock_user_repo.get_by_username.return_value = None
    
    use_case = AuthenticateUserUseCase(
        mock_user_repo, mock_password_service, mock_token_service
    )
    
    request = LoginRequestDTO(username="employee", password="password")
    
    with pytest.raises(UserNotFoundError):
        await use_case(request)


@pytest.mark.asyncio
async def test_authenticate_wrong_password(
    mock_user_repo,
    mock_password_service,
    mock_token_service,
    example_user
):
    mock_user_repo.get_by_username.return_value = example_user
    mock_password_service.verify.return_value = False
    
    use_case = AuthenticateUserUseCase(
        mock_user_repo, mock_password_service, mock_token_service
    )
    
    request = LoginRequestDTO(username="employee", password="password")
    
    with pytest.raises(UserNotFoundError):
        await use_case(request)