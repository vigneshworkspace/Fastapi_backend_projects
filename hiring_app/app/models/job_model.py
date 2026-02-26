from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.db import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, unique=True, index=True)
    description = Column(String, index=True)
    salary = Column(Integer, index=True)
    company_id = Column(Integer, nullable=False, index=True)

    applications = relationship("Application", back_populates="job")

