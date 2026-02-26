from fastapi import APIRouter, Depends, status
from app.schemas.loan_schema import LoanCreate, LoanResponse, LoanListResponse, LoanStatusUpdate
from app.services.loan_service import LoanService
from app.dependencies.loan_dependency import get_loan_service

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.post("/", response_model=LoanResponse, status_code=status.HTTP_201_CREATED)
def submit_loan_application(
    loan_data: LoanCreate,
    service: LoanService = Depends(get_loan_service),
):
    return service.submit_application(
        applicant_name=loan_data.applicant_name,
        income=loan_data.income,
        loan_amount=loan_data.loan_amount,
    )


@router.get("/", response_model=list[LoanListResponse])
def get_all_loans(service: LoanService = Depends(get_loan_service)):
    return service.get_all_loans()


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan_by_id(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    return service.get_loan(loan_id)


@router.put("/{loan_id}/approve", response_model=LoanStatusUpdate)
def approve_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    service.approve_loan(loan_id)
    return LoanStatusUpdate(message="Loan approved successfully", status="APPROVED")


@router.put("/{loan_id}/reject", response_model=LoanStatusUpdate)
def reject_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    service.reject_loan(loan_id)
    return LoanStatusUpdate(message="Loan rejected", status="REJECTED")
