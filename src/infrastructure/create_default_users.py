from uuid import uuid4

from src.domain.entities.user import User, UserRole
from src.domain.interfaces.user import UserRepository
from src.infrastructure.services.passsword import BcryptPasswordService


async def create_default_admin(
    user_repo: UserRepository, password_service: BcryptPasswordService
) -> None:

    existing_admin: User | None = await user_repo.get_by_username("admin")

    if not existing_admin:
        hashed_password: str = password_service.hash("admin")

        admin_user = User(
            id=uuid4(),
            username="admin",
            password_hash=hashed_password,
            role=UserRole.ADMIN,
        )

        await user_repo.save(admin_user)
        print("Администратор создан (логин: admin, пароль: admin)")
    else:
        print("️ Администратор уже существует в БД (логин: admin, пароль: admin)")


async def create_default_employees(user_repo: UserRepository, password_service: BcryptPasswordService) -> None:
    employees_data = [
        {"username": "employee1", "password": "employee1"},
        {"username": "employee2", "password": "employee2"},
    ]
    
    for emp_data in employees_data:
        existing_user: User | None = await user_repo.get_by_username(emp_data["username"])
        
        if not existing_user:
            hashed_password = password_service.hash(emp_data["password"])
            
            employee = User(
                id=uuid4(),
                username=emp_data["username"],
                password_hash=hashed_password,
                role=UserRole.EMPLOYEE
            )
            
            await user_repo.save(employee)
            print(f"Сотрудник создан (логин: {emp_data['username']}, пароль: {emp_data['password']})")
        else:
            print(f"Сотрудник {emp_data['username']} уже существует в БД (логин: {emp_data['username']}, пароль: {emp_data['password']})")