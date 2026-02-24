"""Service layer for Student business logic."""

from fastapi import HTTPException, status

from app.models.student_model import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import StudentCreate


class StudentService:
    """Contains business logic for Student operations."""

    def __init__(self, student_repository: StudentRepository):
        self.student_repository = student_repository

    def register_student(self, data: StudentCreate) -> Student:
        """Register a new student."""
        student = self.student_repository.create(
            name=data.name,
            email=data.email,
        )
        return student

    def get_student_by_id(self, student_id: int) -> Student:
        """Get a student by ID. Raises 404 if not found."""
        student = self.student_repository.get_by_id(student_id)
        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found",
            )
        return student
