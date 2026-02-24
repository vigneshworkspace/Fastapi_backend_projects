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
    return service.create_course(data)


@router.get("", response_model=list[CourseResponse])
def list_courses(
    service: CourseService = Depends(get_course_service),
):
    """List all available courses."""
    return service.get_all_courses()


@router.get("/{course_id}", response_model=CourseResponse)
def get_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
):
    """Get a course by ID."""
    return service.get_course_by_id(course_id)
