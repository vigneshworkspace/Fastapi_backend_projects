"""Pydantic schemas for Student validation."""

from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):
    """Schema for creating a new student."""
    name: str
    email: EmailStr


class StudentResponse(BaseModel):
    """Schema for student response."""
    id: int
    name: str
    email: EmailStr
