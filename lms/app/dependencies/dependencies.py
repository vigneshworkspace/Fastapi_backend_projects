"""Dependency Injection providers for FastAPI."""

from app.core.db import db
from app.repositories.course_repository import CourseRepository
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.student_repository import StudentRepository
from app.services.course_service import CourseService
from app.services.enrollment_service import EnrollmentService
from app.services.student_service import StudentService

# ── Repository Instances ──
student_repository = StudentRepository(db)
course_repository = CourseRepository(db)
enrollment_repository = EnrollmentRepository(db)

# ── Service Instances ──
student_service = StudentService(student_repository)
course_service = CourseService(course_repository)
enrollment_service = EnrollmentService(
    enrollment_repository,
    student_repository,
    course_repository,
)


# ── Dependency Providers (used by FastAPI's Depends) ──

def get_student_service() -> StudentService:
    """Provide StudentService instance."""
    return student_service


def get_course_service() -> CourseService:
    """Provide CourseService instance."""
    return course_service


def get_enrollment_service() -> EnrollmentService:
    """Provide EnrollmentService instance."""
    return enrollment_service
