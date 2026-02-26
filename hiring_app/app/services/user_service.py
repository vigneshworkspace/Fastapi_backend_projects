from sqlalchemy.orm import Session
from app.repositories.user import UserRepository
from app.models.user_model import User
from app.schemas.users import UserCreate, UserUpdate
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateEmailException,
)
from app.core.logger import logger
import hashlib


def _hash_password(password: str) -> str:
    """Simple SHA-256 hash (replace with bcrypt in production)."""
    return hashlib.sha256(password.encode()).hexdigest()


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate) -> User:
        if self.repo.get_user_by_email(data.email):
            raise DuplicateEmailException(data.email)

        user = User(
            name=data.name,
            email=data.email,
            role=data.role,
            hashed_password=_hash_password(data.password),
        )
        logger.info(f"Creating user: {data.email}")
        return self.repo.create_user(user)

    def get_user(self, user_id: int) -> User:
        user = self.repo.get_user_by_id(user_id)
        if not user:
            raise UserNotFoundException(user_id)
        return user

    def get_all_users(self, skip: int = 0, limit: int = 10) -> list[User]:
        return self.repo.get_all_users(skip, limit)

    def update_user(self, user_id: int, data: UserUpdate) -> User:
        if not self.repo.get_user_by_id(user_id):
            raise UserNotFoundException(user_id)
        updates = data.model_dump(exclude_none=True)
        updated = self.repo.update_user(user_id, updates)
        logger.info(f"Updated user id={user_id}")
        return updated

    def delete_user(self, user_id: int) -> User:
        user = self.repo.delete_user(user_id)
        if not user:
            raise UserNotFoundException(user_id)
        logger.info(f"Deleted user id={user_id}")
        return user
