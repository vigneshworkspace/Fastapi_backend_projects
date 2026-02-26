from sqlalchemy.orm import Session
from app.repositories.application import ApplicationRepository
from app.repositories.user import UserRepository
from app.repositories.job import JobRepository
from app.models.application_model import Application
from app.schemas.application import ApplicationCreate, ApplicationUpdate
from app.exceptions.custom_exceptions import (
    ApplicationNotFoundException,
    UserNotFoundException,
    JobNotFoundException,
    AlreadyAppliedException,
)
from app.core.logger import logger


class ApplicationService:
    def __init__(self, db: Session):
        self.repo = ApplicationRepository(db)
        self.user_repo = UserRepository(db)
        self.job_repo = JobRepository(db)

    def apply_for_job(self, data: ApplicationCreate) -> Application:
        if not self.user_repo.get_user_by_id(data.user_id):
            raise UserNotFoundException(data.user_id)

        if not self.job_repo.get_job_by_id(data.job_id):
            raise JobNotFoundException(data.job_id)

        if self.repo.already_applied(data.user_id, data.job_id):
            raise AlreadyAppliedException(data.user_id, data.job_id)

        application = Application(
            user_id=data.user_id,
            job_id=data.job_id,
            status="applied",
        )
        logger.info(f"User id={data.user_id} applying for job id={data.job_id}")
        return self.repo.create_application(application)

    def get_application(self, application_id: int) -> Application:
        application = self.repo.get_application_by_id(application_id)
        if not application:
            raise ApplicationNotFoundException(application_id)
        return application

    def get_all_applications(
        self, skip: int = 0, limit: int = 10
    ) -> list[Application]:
        return self.repo.get_all_applications(skip, limit)

    def get_user_applications(
        self, user_id: int, skip: int = 0, limit: int = 10
    ) -> list[Application]:
        if not self.user_repo.get_user_by_id(user_id):
            raise UserNotFoundException(user_id)
        return self.repo.get_applications_by_user(user_id, skip, limit)

    def update_status(
        self, application_id: int, data: ApplicationUpdate
    ) -> Application:
        application = self.repo.update_status(application_id, data.status)
        if not application:
            raise ApplicationNotFoundException(application_id)
        logger.info(f"Updated application id={application_id} status to {data.status}")
        return application
