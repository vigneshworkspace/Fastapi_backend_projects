"""Course data model."""

from pydantic import BaseModel


class Course(BaseModel):
    """Represents a Course entity."""

    id: int
    title: str
    duration: int
