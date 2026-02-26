"""Repository layer for Student data access."""

from typing import Optional

from app.core.db import InMemoryDB
from app.models.student_model import Student


class StudentRepository:
    """Handles all database operations for Students."""

    def __init__(self, db: InMemoryDB):
        self.db = db

    def create(self, name: str, email: str) -> Student:
        """Create a new student and store in the database."""
        student_id = self.db.next_student_id()
        student = Student(id=student_id, name=name, email=email)
        self.db.students[student_id] = student
        return student

    def get_by_id(self, student_id: int) -> Optional[Student]:
        """Retrieve a student by their ID."""
        return self.db.students.get(student_id)

    def get_all(self) -> list[Student]:
        """Retrieve all students."""
        return list(self.db.students.values())
