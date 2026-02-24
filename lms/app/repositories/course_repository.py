"""Repository layer for Course data access."""

from typing import Optional

from app.core.db import InMemoryDB
from app.models.course_model import Course


class CourseRepository:
    """Handles all database operations for Courses."""

    def __init__(self, db: InMemoryDB):
        self.db = db

    def create(self, title: str, duration: int) -> Course:
        """Create a new course and store in the database."""
        course_id = self.db.next_course_id()
        course = Course(id=course_id, title=title, duration=duration)
        self.db.courses[course_id] = course
        return course

    def get_by_id(self, course_id: int) -> Optional[Course]:
        """Retrieve a course by its ID."""
        return self.db.courses.get(course_id)

    def get_all(self) -> list[Course]:
        """Retrieve all courses."""
        return list(self.db.courses.values())
