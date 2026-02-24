"""Enrollment data model."""


class Enrollment:
    """Represents an Enrollment entity (many-to-many between Student and Course)."""

    def __init__(self, id: int, student_id: int, course_id: int):
        self.id = id
        self.student_id = student_id
        self.course_id = course_id

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "student_id": self.student_id,
            "course_id": self.course_id,
        }
