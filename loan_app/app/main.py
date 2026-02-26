from fastapi import FastAPI
from app.core.config import settings
from app.core.database import Base, engine
from app.middleware.cors import add_cors_middleware
from app.middleware.logging_middleware import add_logging_middleware
from app.exceptions.exception_handlers import register_exception_handlers
from app.controllers.user_controller import router as user_router
from app.controllers.product_controller import router as product_router
from app.controllers.application_controller import router as application_router
from app.controllers.repayment_controller import router as repayment_router

# Register all models with Base.metadata before create_all
import app.models.user  # noqa: F401
import app.models.loan_product  # noqa: F401
import app.models.loan_application  # noqa: F401
import app.models.repayment  # noqa: F401

# Auto-create tables (use Alembic in production)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Banking Loan Management System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Middleware
add_cors_middleware(app)
add_logging_middleware(app)

# Exception Handlers
register_exception_handlers(app)

# Routers
app.include_router(user_router)
app.include_router(product_router)
app.include_router(application_router)
app.include_router(repayment_router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}
