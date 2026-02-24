class LoanApplication:

    def __init__(self, application_id: int, applicant_name: str, income: float, loan_amount: float, status: str = "PENDING"):
        self.application_id = application_id
        self.applicant_name = applicant_name
        self.income = income
        self.loan_amount = loan_amount
        self.status = status

    def to_dict(self) -> dict:
        return {
            "application_id": self.application_id,
            "applicant_name": self.applicant_name,
            "income": self.income,
            "loan_amount": self.loan_amount,
            "status": self.status,
        }
