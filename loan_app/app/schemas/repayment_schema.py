from pydantic import BaseModel, Field
from typing import Literal
import datetime


class RepaymentCreate(BaseModel):
    loan_application_id: int = Field(..., gt=0)
    amount_paid: float = Field(..., gt=0)
    payment_date: datetime.date = Field(default_factory=datetime.date.today)
    payment_status: Literal["completed", "pending"] = "completed"


class RepaymentResponse(BaseModel):
    id: int
    loan_application_id: int
    amount_paid: float
    payment_date: datetime.date
    payment_status: str

    class Config:
        from_attributes = True
