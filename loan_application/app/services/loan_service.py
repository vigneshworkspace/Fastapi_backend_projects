from fastapi import HTTPException, status
from app.models.loan_model import LoanApplication
from app.repositories.loan_repository import LoanRepository


class LoanService:

    ELIGIBILITY_MULTIPLIER = 10

    def __init__(self, repository: LoanRepository):
        self.repository = repository

    def submit_application(self, applicant_name: str, income: float, loan_amount: float) -> LoanApplication:
        loan = self.repository.create_loan(applicant_name, income, loan_amount)
        if loan_amount > income * self.ELIGIBILITY_MULTIPLIER:
            updated = self.repository.update_status(loan.application_id, "REJECTED")
            return updated or loan
        return loan

    def get_loan(self, loan_id: int) -> LoanApplication:
        loan = self.repository.get_loan_by_id(loan_id)
        if not loan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Loan application not found",
            )
        return loan

    def get_all_loans(self) -> list[LoanApplication]:
        return self.repository.get_all_loans()

    def approve_loan(self, loan_id: int) -> LoanApplication:
        loan = self.get_loan(loan_id)

        if loan.status != "PENDING":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only pending loans can be approved",
            )

        if loan.loan_amount > loan.income * self.ELIGIBILITY_MULTIPLIER:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Loan amount exceeds eligibility limit",
            )

        return self.repository.update_status(loan_id, "APPROVED") or loan  # type: ignore[return-value]

    def reject_loan(self, loan_id: int) -> LoanApplication:
        loan = self.get_loan(loan_id)

        if loan.status != "PENDING":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only pending loans can be rejected",
            )

        return self.repository.update_status(loan_id, "REJECTED") or loan  # type: ignore[return-value]
