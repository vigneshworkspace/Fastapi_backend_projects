"""
Loan Application & Approval Management System API
Application entry point.
- Creates FastAPI instance
- Registers middleware
- Includes routers
"""

from fastapi import FastAPI
from app.core.config import APP_TITLE, APP_DESCRIPTION, APP_VERSION
from app.controllers.loan_controller import router as loan_router
from app.middleware.cors import add_cors_middleware

app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
)

# Register middleware
add_cors_middleware(app)

# Include routers
app.include_router(loan_router)
