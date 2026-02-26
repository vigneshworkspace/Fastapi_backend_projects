from sqlalchemy import Column, Integer, Float, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
import datetime


class Repayment(Base):
    __tablename__ = "repayments"

    id = Column(Integer, primary_key=True, index=True)
    loan_application_id = Column(
        Integer, ForeignKey("loan_applications.id"), nullable=False, index=True
    )
    amount_paid = Column(Float, nullable=False)
    payment_date = Column(Date, nullable=False, default=datetime.date.today)
    payment_status = Column(String, nullable=False, default="completed")  # completed | pending

    loan_application = relationship("LoanApplication", back_populates="repayments")
