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
    loan = service.submit_application(
        applicant_name=loan_data.applicant_name,
        income=loan_data.income,
        loan_amount=loan_data.loan_amount,
    )
    return loan.to_dict()


@router.get("/", response_model=list[LoanListResponse])
def get_all_loans(service: LoanService = Depends(get_loan_service)):
    loans = service.get_all_loans()
    return [
        {
            "application_id": loan.application_id,
            "applicant_name": loan.applicant_name,
            "loan_amount": loan.loan_amount,
            "status": loan.status,
        }
        for loan in loans
    ]


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan_by_id(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    loan = service.get_loan(loan_id)
    return loan.to_dict()


@router.put("/{loan_id}/approve", response_model=LoanStatusUpdate)
def approve_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    service.approve_loan(loan_id)
    return {"message": "Loan approved successfully", "status": "APPROVED"}


@router.put("/{loan_id}/reject", response_model=LoanStatusUpdate)
def reject_loan(
    loan_id: int,
    service: LoanService = Depends(get_loan_service),
):
    service.reject_loan(loan_id)
    return {"message": "Loan rejected", "status": "REJECTED"}
