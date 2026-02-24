"""Pydantic schemas for Enrollment validation."""

from pydantic import BaseModel


class EnrollmentCreate(BaseModel):
    """Schema for creating a new enrollment."""
    student_id: int
    course_id: int


class EnrollmentResponse(BaseModel):
    """Schema for enrollment response."""
    id: int
    student_id: int
    course_id: int


class StudentEnrollmentResponse(BaseModel):
    """Schema for showing a student's enrolled course."""
    course_id: int
    course_title: str
