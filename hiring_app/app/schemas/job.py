from pydantic import BaseModel, Field
from typing import Optional


class JobBase(BaseModel):
    title: str = Field(..., min_length=2)
    description: str = Field(..., min_length=5)
    salary: int = Field(..., gt=0)
    company_id: int = Field(..., gt=0)


class JobCreate(JobBase):
    pass


class JobUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=2)
    description: Optional[str] = Field(None, min_length=5)
    salary: Optional[int] = Field(None, gt=0)
    company_id: Optional[int] = Field(None, gt=0)


class JobResponse(JobBase):
    id: int

    class Config:
        from_attributes = True
