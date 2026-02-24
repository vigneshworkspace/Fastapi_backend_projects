"""Pydantic schemas for Course validation."""

from pydantic import BaseModel


class CourseCreate(BaseModel):
    """Schema for creating a new course."""
    title: str
    duration: int


class CourseResponse(BaseModel):
    """Schema for course response."""
    id: int
    title: str
    duration: int
