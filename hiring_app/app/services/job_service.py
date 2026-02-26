from sqlalchemy.orm import Session
from app.repositories.job import JobRepository
from app.models.job_model import Job
from app.schemas.job import JobCreate, JobUpdate
from app.exceptions.custom_exceptions import (
    JobNotFoundException,
    DuplicateJobTitleException,
)
from app.core.logger import logger


class JobService:
    def __init__(self, db: Session):
        self.repo = JobRepository(db)

    def create_job(self, data: JobCreate) -> Job:
        if self.repo.get_job_by_title(data.title):
            raise DuplicateJobTitleException(data.title)

        job = Job(
            title=data.title,
            description=data.description,
            salary=data.salary,
            company_id=data.company_id,
        )
        logger.info(f"Creating job: {data.title}")
        return self.repo.create_job(job)

    def get_job(self, job_id: int) -> Job:
        job = self.repo.get_job_by_id(job_id)
        if not job:
            raise JobNotFoundException(job_id)
        return job

    def get_all_jobs(self, skip: int = 0, limit: int = 10) -> list[Job]:
        return self.repo.get_all_jobs(skip, limit)

    def update_job(self, job_id: int, data: JobUpdate) -> Job:
        if not self.repo.get_job_by_id(job_id):
            raise JobNotFoundException(job_id)
        updates = data.model_dump(exclude_none=True)
        updated = self.repo.update_job(job_id, updates)
        logger.info(f"Updated job id={job_id}")
        return updated

    def delete_job(self, job_id: int) -> Job:
        job = self.repo.delete_job(job_id)
        if not job:
            raise JobNotFoundException(job_id)
        logger.info(f"Deleted job id={job_id}")
        return job
