from pydantic import BaseModel, Field
from typing import Literal, Optional


class ApplicationCreate(BaseModel):
    user_id: int = Field(..., gt=0)
    job_id: int = Field(..., gt=0)


class ApplicationUpdate(BaseModel):
    status: Literal["applied", "shortlisted", "rejected"]


class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    job_id: int
    status: str

    class Config:
        from_attributes = True
