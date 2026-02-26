from sqlalchemy.orm import Session
from app.models.repayment import Repayment


class RepaymentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, repayment: Repayment) -> Repayment:
        try:
            self.db.add(repayment)
            self.db.commit()
            self.db.refresh(repayment)
            return repayment
        except Exception:
            self.db.rollback()
            raise

    def get_by_id(self, repayment_id: int) -> Repayment | None:
        return self.db.query(Repayment).filter(Repayment.id == repayment_id).first()

    def get_by_loan_application(
        self, loan_application_id: int, skip: int = 0, limit: int = 10
    ) -> list[Repayment]:
        return (
            self.db.query(Repayment)
            .filter(Repayment.loan_application_id == loan_application_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def total_paid(self, loan_application_id: int) -> float:
        repayments = (
            self.db.query(Repayment)
            .filter(Repayment.loan_application_id == loan_application_id)
            .all()
        )
        return sum(r.amount_paid for r in repayments)
