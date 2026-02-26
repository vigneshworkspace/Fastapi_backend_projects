from sqlalchemy.orm import Session
from app.models.job_model import Job


class JobRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_job(self, job: Job) -> Job:
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)
        return job

    def get_job_by_id(self, job_id: int) -> Job | None:
        return self.db.query(Job).filter(Job.id == job_id).first()

    def get_job_by_title(self, title: str) -> Job | None:
        return self.db.query(Job).filter(Job.title == title).first()

    def get_all_jobs(self, skip: int = 0, limit: int = 10) -> list[Job]:
        return self.db.query(Job).offset(skip).limit(limit).all()

    def update_job(self, job_id: int, updates: dict) -> Job | None:
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if not job:
            return None
        for key, value in updates.items():
            if value is not None:
                setattr(job, key, value)
        self.db.commit()
        self.db.refresh(job)
        return job

    def delete_job(self, job_id: int) -> Job | None:
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if not job:
            return None
        self.db.delete(job)
        self.db.commit()
        return job
