from fastapi import HTTPException, status


class UserNotFoundException(HTTPException):
    def __init__(self, user_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id={user_id} not found.",
        )


class LoanProductNotFoundException(HTTPException):
    def __init__(self, product_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan product with id={product_id} not found.",
        )


class LoanApplicationNotFoundException(HTTPException):
    def __init__(self, application_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan application with id={application_id} not found.",
        )


class RepaymentNotFoundException(HTTPException):
    def __init__(self, repayment_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Repayment with id={repayment_id} not found.",
        )


class DuplicateEmailException(HTTPException):
    def __init__(self, email: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with email '{email}' already exists.",
        )


class DuplicateProductNameException(HTTPException):
    def __init__(self, name: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Loan product '{name}' already exists.",
        )


class AmountExceedsLimitException(HTTPException):
    def __init__(self, requested: float, max_allowed: float):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Requested amount {requested} exceeds product "
                f"max_amount of {max_allowed}."
            ),
        )


class UnauthorizedActionException(HTTPException):
    def __init__(self, detail: str = "You are not authorized to perform this action."):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
        )


class InvalidStatusTransitionException(HTTPException):
    def __init__(self, current: str, requested: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot transition loan from '{current}' to '{requested}'.",
        )


class LoanNotApprovedException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Loan must be in 'approved' status before disbursement.",
        )


class LoanAlreadyClosedException(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This loan application is already closed.",
        )
