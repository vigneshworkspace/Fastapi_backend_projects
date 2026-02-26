from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    LoanProductNotFoundException,
    LoanApplicationNotFoundException,
    RepaymentNotFoundException,
    DuplicateEmailException,
    DuplicateProductNameException,
    AmountExceedsLimitException,
    UnauthorizedActionException,
    InvalidStatusTransitionException,
    LoanNotApprovedException,
    LoanAlreadyClosedException,
)


def _handler(exc):
    async def handle(request: Request, error=exc):
        return JSONResponse(
            status_code=error.status_code,
            content={"detail": error.detail},
        )
    return handle


def register_exception_handlers(app: FastAPI) -> None:
    exceptions = [
        UserNotFoundException,
        LoanProductNotFoundException,
        LoanApplicationNotFoundException,
        RepaymentNotFoundException,
        DuplicateEmailException,
        DuplicateProductNameException,
        AmountExceedsLimitException,
        UnauthorizedActionException,
        InvalidStatusTransitionException,
        LoanNotApprovedException,
        LoanAlreadyClosedException,
    ]
    for exc_class in exceptions:
        async def make_handler(request: Request, exc, _cls=exc_class):
            return JSONResponse(
                status_code=exc.status_code,
                content={"detail": exc.detail},
            )
        app.add_exception_handler(exc_class, make_handler)
