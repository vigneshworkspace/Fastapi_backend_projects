from pydantic import BaseModel, Field
from typing import Optional, Literal


class LoanApplicationCreate(BaseModel):
    user_id: int = Field(..., gt=0)
    product_id: int = Field(..., gt=0)
    requested_amount: float = Field(..., gt=0)


class LoanStatusUpdate(BaseModel):
    status: Literal["approved", "rejected", "disbursed", "closed"]
    approved_amount: Optional[float] = Field(None, gt=0)
    processed_by: Optional[int] = Field(None, gt=0)


class LoanApplicationResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    requested_amount: float
    approved_amount: Optional[float]
    status: str
    processed_by: Optional[int]

    class Config:
        from_attributes = True
