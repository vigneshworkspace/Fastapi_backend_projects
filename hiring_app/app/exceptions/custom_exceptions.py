from fastapi import HTTPException, status


class UserNotFoundException(HTTPException):
    def __init__(self, user_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id={user_id} not found.",
        )


class JobNotFoundException(HTTPException):
    def __init__(self, job_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id={job_id} not found.",
        )


class ApplicationNotFoundException(HTTPException):
    def __init__(self, application_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Application with id={application_id} not found.",
        )


class DuplicateEmailException(HTTPException):
    def __init__(self, email: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A user with email '{email}' already exists.",
        )


class DuplicateJobTitleException(HTTPException):
    def __init__(self, title: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A job with title '{title}' already exists.",
        )


class AlreadyAppliedException(HTTPException):
    def __init__(self, user_id: int, job_id: int):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User id={user_id} has already applied for job id={job_id}.",
        )
