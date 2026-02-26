from pydantic import BaseModel, Field
from typing import Optional


class LoanProductCreate(BaseModel):
    product_name: str = Field(..., min_length=2)
    interest_rate: float = Field(..., gt=0, le=100)
    max_amount: float = Field(..., gt=0)
    tenure_months: int = Field(..., gt=0)
    description: Optional[str] = None


class LoanProductUpdate(BaseModel):
    product_name: Optional[str] = Field(None, min_length=2)
    interest_rate: Optional[float] = Field(None, gt=0, le=100)
    max_amount: Optional[float] = Field(None, gt=0)
    tenure_months: Optional[int] = Field(None, gt=0)
    description: Optional[str] = None


class LoanProductResponse(BaseModel):
    id: int
    product_name: str
    interest_rate: float
    max_amount: float
    tenure_months: int
    description: Optional[str]

    class Config:
        from_attributes = True
