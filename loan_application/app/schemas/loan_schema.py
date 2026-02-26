from pydantic import BaseModel, Field


class LoanCreate(BaseModel):
    applicant_name: str = Field(..., min_length=1)
    income: float = Field(..., gt=0)
    loan_amount: float = Field(..., gt=0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "applicant_name": "Rahul Kumar",
                    "income": 50000,
                    "loan_amount": 200000,
                }
            ]
        }
    }


class LoanResponse(BaseModel):
    application_id: int
    applicant_name: str
    income: float
    loan_amount: float
    status: str


class LoanListResponse(BaseModel):
    application_id: int
    applicant_name: str
    loan_amount: float
    status: str


class LoanStatusUpdate(BaseModel):
    message: str
    status: str
