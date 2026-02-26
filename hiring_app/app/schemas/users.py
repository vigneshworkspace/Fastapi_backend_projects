from pydantic import BaseModel, EmailStr, Field
from typing import Literal, Optional


class UserBase(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    role: Literal["admin", "recruiter", "candidate"] = "candidate"


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2)
    email: Optional[EmailStr] = None
    role: Optional[Literal["admin", "recruiter", "candidate"]] = None


class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True

