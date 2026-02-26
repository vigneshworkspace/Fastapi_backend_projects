from sqlalchemy.orm import Session
from app.models.application_model import Application


class ApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_application(self, application: Application) -> Application:
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return application

    def get_application_by_id(self, application_id: int) -> Application | None:
        return (
            self.db.query(Application)
            .filter(Application.id == application_id)
            .first()
        )

    def get_applications_by_user(
        self, user_id: int, skip: int = 0, limit: int = 10
    ) -> list[Application]:
        return (
            self.db.query(Application)
            .filter(Application.user_id == user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_all_applications(
        self, skip: int = 0, limit: int = 10
    ) -> list[Application]:
        return self.db.query(Application).offset(skip).limit(limit).all()

    def update_status(
        self, application_id: int, status: str
    ) -> Application | None:
        application = (
            self.db.query(Application)
            .filter(Application.id == application_id)
            .first()
        )
        if not application:
            return None
        application.status = status
        self.db.commit()
        self.db.refresh(application)
        return application

    def already_applied(self, user_id: int, job_id: int) -> bool:
        return (
            self.db.query(Application)
            .filter(
                Application.user_id == user_id,
                Application.job_id == job_id,
            )
            .first()
            is not None
        )
