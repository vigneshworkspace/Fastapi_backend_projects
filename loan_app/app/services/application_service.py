from sqlalchemy.orm import Session
from app.repositories.application_repository import ApplicationRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.user_repository import UserRepository
from app.models.loan_application import LoanApplication
from app.schemas.application_schema import LoanApplicationCreate, LoanStatusUpdate
from app.exceptions.custom_exceptions import (
    LoanApplicationNotFoundException,
    LoanProductNotFoundException,
    UserNotFoundException,
    AmountExceedsLimitException,
    UnauthorizedActionException,
    InvalidStatusTransitionException,
    LoanNotApprovedException,
    LoanAlreadyClosedException,
)
from app.core.logger import logger

# Valid status transitions
VALID_TRANSITIONS = {
    "pending": ["approved", "rejected"],
    "approved": ["disbursed", "rejected"],
    "disbursed": ["closed"],
    "rejected": [],
    "closed": [],
}


class ApplicationService:
    def __init__(self, db: Session):
        self.repo = ApplicationRepository(db)
        self.product_repo = ProductRepository(db)
        self.user_repo = UserRepository(db)

    def apply_for_loan(self, data: LoanApplicationCreate) -> LoanApplication:
        # Validate user exists and is a customer
        user = self.user_repo.get_by_id(data.user_id)
        if not user:
            raise UserNotFoundException(data.user_id)
        if user.role != "customer":
            raise UnauthorizedActionException("Only customers can apply for loans.")

        # Validate product exists
        product = self.product_repo.get_by_id(data.product_id)
        if not product:
            raise LoanProductNotFoundException(data.product_id)

        # Business Rule: requested amount must not exceed product max
        if data.requested_amount > product.max_amount:
            raise AmountExceedsLimitException(data.requested_amount, product.max_amount)

        application = LoanApplication(
            user_id=data.user_id,
            product_id=data.product_id,
            requested_amount=data.requested_amount,
            status="pending",
        )
        logger.info(f"User id={data.user_id} applying for loan product id={data.product_id}")
        return self.repo.create(application)

    def get_application(self, application_id: int) -> LoanApplication:
        application = self.repo.get_by_id(application_id)
        if not application:
            raise LoanApplicationNotFoundException(application_id)
        return application

    def get_all_applications(self, skip: int = 0, limit: int = 10) -> list[LoanApplication]:
        return self.repo.get_all(skip, limit)

    def update_status(self, application_id: int, data: LoanStatusUpdate) -> LoanApplication:
        application = self.repo.get_by_id(application_id)
        if not application:
            raise LoanApplicationNotFoundException(application_id)

        current_status = application.status

        # Business Rule: already closed loans cannot be modified
        if current_status == "closed":
            raise LoanAlreadyClosedException()

        # Business Rule: disbursement only from approved
        if data.status == "disbursed" and current_status != "approved":
            raise LoanNotApprovedException()

        # Validate transition
        if data.status not in VALID_TRANSITIONS.get(current_status, []):
            raise InvalidStatusTransitionException(current_status, data.status)

        # Business Rule: loan_officer must approve/reject
        if data.status in ["approved", "rejected"] and data.processed_by:
            officer = self.user_repo.get_by_id(data.processed_by)
            if not officer or officer.role != "loan_officer":
                raise UnauthorizedActionException(
                    "Only a loan_officer can approve or reject applications."
                )

        logger.info(
            f"Loan application id={application_id} status: "
            f"{current_status} → {data.status}"
        )
        return self.repo.update_status(
            application_id,
            data.status,
            data.approved_amount,
            data.processed_by,
        )
