"""API routes for Course management."""

from fastapi import APIRouter, Depends, status

from app.dependencies.dependencies import get_course_service
from app.schemas.course_schema import CourseCreate, CourseResponse
from app.services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(
    data: CourseCreate,
    service: CourseService = Depends(get_course_service),
):
    """Create a new course."""
    course = service.create_course(data)
    return course.to_dict()


@router.get("", response_model=list[CourseResponse])
def list_courses(
    service: CourseService = Depends(get_course_service),
):
    """List all available courses."""
    courses = service.get_all_courses()
    return [c.to_dict() for c in courses]


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
):
    """Get a course by ID."""
    course = service.get_course_by_id(course_id)
    return course.to_dict()
