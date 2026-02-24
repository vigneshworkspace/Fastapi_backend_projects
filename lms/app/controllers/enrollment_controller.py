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
    enrollment = service.enroll_student(data)
    return enrollment.to_dict()


@router.get("/enrollments", response_model=list[EnrollmentResponse])
def get_all_enrollments(
    service: EnrollmentService = Depends(get_enrollment_service),
):
    """Get all enrollments."""
    enrollments = service.get_all_enrollments()
    return [e.to_dict() for e in enrollments]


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
    enrollments = service.get_enrollments_by_course(course_id)
    return [e.to_dict() for e in enrollments]
