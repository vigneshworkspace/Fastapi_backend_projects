"""Enrollment data model."""

from pydantic import BaseModel


class Enrollment(BaseModel):
    """Represents an Enrollment entity (many-to-many between Student and Course)."""

    id: int
    student_id: int
    course_id: int
