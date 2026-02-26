from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService

_loan_repository = LoanRepository()


def get_loan_service() -> LoanService:
    return LoanService(repository=_loan_repository)
