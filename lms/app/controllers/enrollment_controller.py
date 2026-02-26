"""API routes for Enrollment management."""

from fastapi import APIRouter, Depends, status

from app.dependencies.dependencies import get_enrollment_service
from app.schemas.enrollment_schema import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentEnrollmentResponse,
)
from app.services.enrollment_service import EnrollmentService

router = APIRouter(tags=["Enrollments"])


@router.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def enroll_student(
    data: EnrollmentCreate,
    service: EnrollmentService = Depends(get_enrollment_service),
):
    """Enroll a student in a course."""
    return service.enroll_student(data)


@router.get("/enrollments", response_model=list[EnrollmentResponse])
def get_all_enrollments(
    service: EnrollmentService = Depends(get_enrollment_service),
):
    """Get all enrollments."""
    return service.get_all_enrollments()


@router.get(
    "/students/{student_id}/enrollments",
    response_model=list[StudentEnrollmentResponse],
)
def get_enrollments_by_student(
    student_id: int,
    service: EnrollmentService = Depends(get_enrollment_service),
):
    """Get all enrollments for a specific student."""
    return service.get_enrollments_by_student(student_id)


@router.get(
    "/courses/{course_id}/enrollments",
    response_model=list[EnrollmentResponse],
)
def get_enrollments_by_course(
    course_id: int,
    service: EnrollmentService = Depends(get_enrollment_service),
):
    """Get all enrollments for a specific course."""
    return service.get_enrollments_by_course(course_id)
