from pydantic import BaseModel


class LoanApplication(BaseModel):
    """Represents a Loan Application entity."""

    application_id: int
    applicant_name: str
    income: float
    loan_amount: float
    status: str = "PENDING"
