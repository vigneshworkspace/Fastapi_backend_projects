"""
In-memory database storage for the LMS application.
Uses simple dictionaries to store data with auto-incrementing IDs.
"""

from app.models.course_model import Course
from app.models.enrollment_model import Enrollment
from app.models.student_model import Student


class InMemoryDB:
    """Simulates a database using in-memory dictionaries."""

    def __init__(self):
        self.students: dict[int, Student] = {}
        self.courses: dict[int, Course] = {}
        self.enrollments: dict[int, Enrollment] = {}
        self._student_id_counter: int = 0
        self._course_id_counter: int = 0
        self._enrollment_id_counter: int = 0

    def next_student_id(self) -> int:
        self._student_id_counter += 1
        return self._student_id_counter

    def next_course_id(self) -> int:
        self._course_id_counter += 1
        return self._course_id_counter

    def next_enrollment_id(self) -> int:
        self._enrollment_id_counter += 1
        return self._enrollment_id_counter


# Singleton database instance
db = InMemoryDB()
