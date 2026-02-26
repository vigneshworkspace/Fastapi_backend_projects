from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.application import ApplicationCreate, ApplicationUpdate, ApplicationResponse
from app.services.application_service import ApplicationService
from typing import List

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/", response_model=ApplicationResponse, status_code=201)
def apply_for_job(data: ApplicationCreate, db: Session = Depends(get_db)):
    return ApplicationService(db).apply_for_job(data)


@router.get("/", response_model=List[ApplicationResponse])
def list_applications(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return ApplicationService(db).get_all_applications(skip, limit)


@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    return ApplicationService(db).get_application(application_id)


@router.put("/{application_id}/status", response_model=ApplicationResponse)
def update_application_status(
    application_id: int,
    data: ApplicationUpdate,
    db: Session = Depends(get_db),
):
    return ApplicationService(db).update_status(application_id, data)
