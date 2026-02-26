from sqlalchemy.orm import Session
from app.repositories.repayment_repository import RepaymentRepository
from app.repositories.application_repository import ApplicationRepository
from app.models.repayment import Repayment
from app.schemas.repayment_schema import RepaymentCreate
from app.exceptions.custom_exceptions import (
    LoanApplicationNotFoundException,
    LoanAlreadyClosedException,
    LoanNotApprovedException,
)
from app.core.logger import logger


class RepaymentService:
    def __init__(self, db: Session):
        self.repo = RepaymentRepository(db)
        self.app_repo = ApplicationRepository(db)

    def add_repayment(self, data: RepaymentCreate) -> Repayment:
        # Validate loan application exists
        application = self.app_repo.get_by_id(data.loan_application_id)
        if not application:
            raise LoanApplicationNotFoundException(data.loan_application_id)

        # Business Rule: repayments only on disbursed loans
        if application.status not in ("disbursed", "closed"):
            raise LoanNotApprovedException()

        # Business Rule: closed loans have no further repayments
        if application.status == "closed":
            raise LoanAlreadyClosedException()

        repayment = Repayment(
            loan_application_id=data.loan_application_id,
            amount_paid=data.amount_paid,
            payment_date=data.payment_date,
            payment_status=data.payment_status,
        )
        result = self.repo.create(repayment)

        # Business Rule: auto-close loan if fully repaid
        total_paid = self.repo.total_paid(data.loan_application_id)
        approved = application.approved_amount or application.requested_amount
        if total_paid >= approved:
            self.app_repo.update_status(data.loan_application_id, "closed")
            logger.info(
                f"Loan application id={data.loan_application_id} "
                f"fully repaid and closed. Total paid: {total_paid}"
            )

        logger.info(
            f"Repayment of {data.amount_paid} added to "
            f"loan application id={data.loan_application_id}"
        )
        return result

    def get_repayments_for_loan(
        self, loan_application_id: int, skip: int = 0, limit: int = 10
    ) -> list[Repayment]:
        if not self.app_repo.get_by_id(loan_application_id):
            raise LoanApplicationNotFoundException(loan_application_id)
        return self.repo.get_by_loan_application(loan_application_id, skip, limit)
