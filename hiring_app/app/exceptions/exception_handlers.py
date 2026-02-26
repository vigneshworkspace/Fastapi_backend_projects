from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    JobNotFoundException,
    ApplicationNotFoundException,
    DuplicateEmailException,
    DuplicateJobTitleException,
    AlreadyAppliedException,
)


async def user_not_found_handler(request: Request, exc: UserNotFoundException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def job_not_found_handler(request: Request, exc: JobNotFoundException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def application_not_found_handler(
    request: Request, exc: ApplicationNotFoundException
):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def duplicate_email_handler(request: Request, exc: DuplicateEmailException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def duplicate_job_title_handler(
    request: Request, exc: DuplicateJobTitleException
):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


async def already_applied_handler(request: Request, exc: AlreadyAppliedException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


def register_exception_handlers(app):
    app.add_exception_handler(UserNotFoundException, user_not_found_handler)
    app.add_exception_handler(JobNotFoundException, job_not_found_handler)
    app.add_exception_handler(
        ApplicationNotFoundException, application_not_found_handler
    )
    app.add_exception_handler(DuplicateEmailException, duplicate_email_handler)
    app.add_exception_handler(DuplicateJobTitleException, duplicate_job_title_handler)
    app.add_exception_handler(AlreadyAppliedException, already_applied_handler)
