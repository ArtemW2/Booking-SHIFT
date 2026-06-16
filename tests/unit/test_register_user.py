import pytest

from src.application.dtos import RegisterUserRequest
from src.application.use_cases.create_user import RegisterUserUseCase
from src.domain.entities.user import UserRole
from src.domain.exceptions import UserAlreadyExistsError


@pytest.mark.asyncio
async def test_register_user_success(
    mock_user_repo,
    mock_password_service
):
    mock_user_repo.get_by_username.return_value = None
    mock_password_service.hash.return_value = "hashed_password"
    
    use_case = RegisterUserUseCase(mock_user_repo, mock_password_service)
    
    request = RegisterUserRequest(
        username="new_user",
        password="password123",
        role=UserRole.EMPLOYEE
    )
    
    result = await use_case(request)
    
    assert result.username == "new_user"
    assert result.role == UserRole.EMPLOYEE
    mock_user_repo.save.assert_called_once()


@pytest.mark.asyncio
async def test_register_user_already_exists(
    mock_user_repo,
    mock_password_service,
    example_user
):

    mock_user_repo.get_by_username.return_value = example_user
    
    use_case = RegisterUserUseCase(mock_user_repo, mock_password_service)
    
    request = RegisterUserRequest(
        username="test_user",
        password="password123",
        role=UserRole.EMPLOYEE
    )
    
    with pytest.raises(UserAlreadyExistsError):
        await use_case(request)


@pytest.mark.asyncio
async def test_register_admin_user(
    mock_user_repo,
    mock_password_service
):
    mock_user_repo.get_by_username.return_value = None
    mock_password_service.hash.return_value = "hashed_password"
    
    use_case = RegisterUserUseCase(mock_user_repo, mock_password_service)
    
    request = RegisterUserRequest(
        username="new_admin",
        password="password123",
        role=UserRole.ADMIN
    )
    
    result = await use_case(request)
    
    assert result.role == UserRole.ADMIN
    mock_user_repo.save.assert_called_once()