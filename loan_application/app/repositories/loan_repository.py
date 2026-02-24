from typing import Optional
from app.models.loan_model import LoanApplication


class LoanRepository:

    def __init__(self):
        self._loans: dict[int, LoanApplication] = {}
        self._counter: int = 0

    def create_loan(self, applicant_name: str, income: float, loan_amount: float) -> LoanApplication:
        self._counter += 1
        loan = LoanApplication(
            application_id=self._counter,
            applicant_name=applicant_name,
            income=income,
            loan_amount=loan_amount,
        )
        self._loans[loan.application_id] = loan
        return loan

    def get_loan_by_id(self, loan_id: int) -> Optional[LoanApplication]:
        return self._loans.get(loan_id)

    def get_all_loans(self) -> list[LoanApplication]:
        return list(self._loans.values())

    def update_status(self, loan_id: int, status: str) -> Optional[LoanApplication]:
        loan = self._loans.get(loan_id)
        if loan:
            updated_loan = loan.model_copy(update={"status": status})
            self._loans[loan_id] = updated_loan
            return updated_loan
        return None
