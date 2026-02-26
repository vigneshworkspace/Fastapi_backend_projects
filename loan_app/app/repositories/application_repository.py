from sqlalchemy.orm import Session
from app.models.loan_application import LoanApplication


class ApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, application: LoanApplication) -> LoanApplication:
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return application

    def get_by_id(self, application_id: int) -> LoanApplication | None:
        return (
            self.db.query(LoanApplication)
            .filter(LoanApplication.id == application_id)
            .first()
        )

    def get_all(self, skip: int = 0, limit: int = 10) -> list[LoanApplication]:
        return self.db.query(LoanApplication).offset(skip).limit(limit).all()

    def update_status(
        self,
        application_id: int,
        status: str,
        approved_amount: float | None = None,
        processed_by: int | None = None,
    ) -> LoanApplication | None:
        application = self.get_by_id(application_id)
        if not application:
            return None
        try:
            application.status = status
            if approved_amount is not None:
                application.approved_amount = approved_amount
            if processed_by is not None:
                application.processed_by = processed_by
            self.db.commit()
            self.db.refresh(application)
            return application
        except Exception:
            self.db.rollback()
            raise
