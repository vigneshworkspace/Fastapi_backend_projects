from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.application_schema import (
    LoanApplicationCreate,
    LoanStatusUpdate,
    LoanApplicationResponse,
)
from app.services.application_service import ApplicationService

router = APIRouter(prefix="/loan-applications", tags=["Loan Applications"])


@router.post("/", response_model=LoanApplicationResponse, status_code=201)
def apply_for_loan(data: LoanApplicationCreate, db: Session = Depends(get_db)):
    return ApplicationService(db).apply_for_loan(data)


@router.get("/", response_model=List[LoanApplicationResponse])
def list_applications(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return ApplicationService(db).get_all_applications(skip, limit)


@router.get("/{application_id}", response_model=LoanApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    return ApplicationService(db).get_application(application_id)


@router.put("/{application_id}/status", response_model=LoanApplicationResponse)
def update_status(
    application_id: int,
    data: LoanStatusUpdate,
    db: Session = Depends(get_db),
):
    return ApplicationService(db).update_status(application_id, data)
