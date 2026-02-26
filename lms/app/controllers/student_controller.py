"""API routes for Student management."""

from fastapi import APIRouter, Depends, status

from app.dependencies.dependencies import get_student_service
from app.schemas.student_schema import StudentCreate, StudentResponse
from app.services.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def register_student(
    data: StudentCreate,
    service: StudentService = Depends(get_student_service),
):
    """Register a new student."""
    return service.register_student(data)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
):
    """Get a student by ID."""
    return service.get_student_by_id(student_id)
