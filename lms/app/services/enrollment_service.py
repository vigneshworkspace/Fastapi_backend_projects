"""Service layer for Enrollment business logic."""

from fastapi import HTTPException, status

from app.models.enrollment_model import Enrollment
from app.repositories.course_repository import CourseRepository
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.student_repository import StudentRepository
from app.schemas.enrollment_schema import EnrollmentCreate, StudentEnrollmentResponse


class EnrollmentService:
    """Contains business logic for Enrollment operations."""

    def __init__(
        self,
        enrollment_repository: EnrollmentRepository,
        student_repository: StudentRepository,
        course_repository: CourseRepository,
    ):
        self.enrollment_repository = enrollment_repository
        self.student_repository = student_repository
        self.course_repository = course_repository

    def enroll_student(self, data: EnrollmentCreate) -> Enrollment:
        """
        Enroll a student in a course.
        Business rules:
        - Student must exist
        - Course must exist
        - Student cannot enroll in the same course twice
        """
        # Validate student exists
        student = self.student_repository.get_by_id(data.student_id)
        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found",
            )

        # Validate course exists
        course = self.course_repository.get_by_id(data.course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Course not found",
            )

        # Check for duplicate enrollment
        if self.enrollment_repository.exists(data.student_id, data.course_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Already enrolled",
            )

        enrollment = self.enrollment_repository.create(
            student_id=data.student_id,
            course_id=data.course_id,
        )
        return enrollment

    def get_all_enrollments(self) -> list[Enrollment]:
        """Get all enrollments."""
        return self.enrollment_repository.get_all()

    def get_enrollments_by_student(self, student_id: int) -> list[StudentEnrollmentResponse]:
        """Get all enrollments for a specific student with course details."""
        # Validate student exists
        student = self.student_repository.get_by_id(student_id)
        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found",
            )

        enrollments = self.enrollment_repository.get_by_student_id(student_id)
        result = []
        for enrollment in enrollments:
            course = self.course_repository.get_by_id(enrollment.course_id)
            if course:
                result.append(
                    StudentEnrollmentResponse(
                        course_id=course.id,
                        course_title=course.title,
                    )
                )
        return result

    def get_enrollments_by_course(self, course_id: int) -> list[Enrollment]:
        """Get all enrollments for a specific course."""
        # Validate course exists
        course = self.course_repository.get_by_id(course_id)
        if not course:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Course not found",
            )

        return self.enrollment_repository.get_by_course_id(course_id)
