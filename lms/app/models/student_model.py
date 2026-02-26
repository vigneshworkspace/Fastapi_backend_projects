"""Student data model."""

from pydantic import BaseModel, EmailStr


class Student(BaseModel):
    """Represents a Student entity."""

    id: int
    name: str
    email: EmailStr
