"""Repository layer for Enrollment data access."""

from typing import Optional

from app.core.db import InMemoryDB
from app.models.enrollment_model import Enrollment


class EnrollmentRepository:
    """Handles all database operations for Enrollments."""

    def __init__(self, db: InMemoryDB):
        self.db = db

    def create(self, student_id: int, course_id: int) -> Enrollment:
        """Create a new enrollment and store in the database."""
        enrollment_id = self.db.next_enrollment_id()
        enrollment = Enrollment(
            id=enrollment_id,
            student_id=student_id,
            course_id=course_id,
        )
        self.db.enrollments[enrollment_id] = enrollment
        return enrollment

    def get_by_id(self, enrollment_id: int) -> Optional[Enrollment]:
        """Retrieve an enrollment by its ID."""
        return self.db.enrollments.get(enrollment_id)

    def get_all(self) -> list[Enrollment]:
        """Retrieve all enrollments."""
        return list(self.db.enrollments.values())

    def get_by_student_id(self, student_id: int) -> list[Enrollment]:
        """Retrieve all enrollments for a specific student."""
        return [
            e for e in self.db.enrollments.values()
            if e.student_id == student_id
        ]

    def get_by_course_id(self, course_id: int) -> list[Enrollment]:
        """Retrieve all enrollments for a specific course."""
        return [
            e for e in self.db.enrollments.values()
            if e.course_id == course_id
        ]

    def exists(self, student_id: int, course_id: int) -> bool:
        """Check if an enrollment already exists for the given student and course."""
        return any(
            e.student_id == student_id and e.course_id == course_id
            for e in self.db.enrollments.values()
        )
