import hashlib
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.schemas.user_schema import UserCreate, UserUpdate
from app.exceptions.custom_exceptions import UserNotFoundException, DuplicateEmailException
from app.core.logger import logger


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate) -> User:
        if self.repo.get_by_email(data.email):
            raise DuplicateEmailException(data.email)
        user = User(
            name=data.name,
            email=data.email,
            role=data.role,
            hashed_password=_hash_password(data.password),
        )
        logger.info(f"Creating user: {data.email}")
        return self.repo.create(user)

    def get_user(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundException(user_id)
        return user

    def get_all_users(self, skip: int = 0, limit: int = 10) -> list[User]:
        return self.repo.get_all(skip, limit)

    def update_user(self, user_id: int, data: UserUpdate) -> User:
        if not self.repo.get_by_id(user_id):
            raise UserNotFoundException(user_id)
        updated = self.repo.update(user_id, data.model_dump(exclude_none=True))
        logger.info(f"Updated user id={user_id}")
        return updated

    def delete_user(self, user_id: int) -> User:
        user = self.repo.delete(user_id)
        if not user:
            raise UserNotFoundException(user_id)
        logger.info(f"Deleted user id={user_id}")
        return user
