"""Service layer for Course business logic."""

from fastapi import HTTPException, status

from app.models.course_model import Course
from app.repositories.course_repository import CourseRepository
from app.schemas.course_schema import CourseCreate


class CourseService:
    """Contains business logic for Course operations."""

    def __init__(self, course_repository: CourseRepository):
        self.course_repository = course_repository

    def create_course(self, data: CourseCreate) -> Course:
        """Create a new course."""
        course = self.course_repository.create(
            title=data.title,
            duration=data.duration,
        )
        return course

    def get_course_by_id(self, course_id: int) -> Course:
        """Get a course by ID. Raises 404 if not found."""
        course = self.course_repository.get_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Course not found",
            )
        return course

    def get_all_courses(self) -> list[Course]:
        """Get all available courses."""
        return self.course_repository.get_all()
