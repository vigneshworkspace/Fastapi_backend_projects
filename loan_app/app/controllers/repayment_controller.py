from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.repayment_schema import RepaymentCreate, RepaymentResponse
from app.services.repayment_service import RepaymentService

router = APIRouter(tags=["Repayments"])


@router.post("/repayments", response_model=RepaymentResponse, status_code=201)
def add_repayment(data: RepaymentCreate, db: Session = Depends(get_db)):
    return RepaymentService(db).add_repayment(data)


@router.get(
    "/loan-applications/{loan_application_id}/repayments",
    response_model=List[RepaymentResponse],
)
def get_repayments(
    loan_application_id: int,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    return RepaymentService(db).get_repayments_for_loan(loan_application_id, skip, limit)
