from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    role = Column(String, nullable=False, default="customer")  # admin | loan_officer | customer
    hashed_password = Column(String, nullable=False)

    # Customer: loans they applied for
    loan_applications = relationship(
        "LoanApplication",
        foreign_keys="LoanApplication.user_id",
        back_populates="customer",
    )

    # Loan officer: loans they processed
    processed_applications = relationship(
        "LoanApplication",
        foreign_keys="LoanApplication.processed_by",
        back_populates="loan_officer",
    )
