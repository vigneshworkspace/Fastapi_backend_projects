from fastapi import FastAPI
from app.core.config import settings
from app.core.db import Base, engine
from app.middleware.cors import add_cors_middleware
from app.middleware.logging import add_logging_middleware
from app.exceptions.exception_handlers import register_exception_handlers
from app.controller.user_controller import router as user_router
from app.controller.job_controller import router as job_router
from app.controller.application_controller import router as application_router

# Import all models so SQLAlchemy registers them with Base.metadata
import app.models.user_model  # noqa: F401
import app.models.job_model  # noqa: F401
import app.models.application_model  # noqa: F401

# Create tables (use Alembic in production)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Hiring Application Backend",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# --- Middleware ---
add_cors_middleware(app)
add_logging_middleware(app)

# --- Exception Handlers ---
register_exception_handlers(app)

# --- Routers ---
app.include_router(user_router)
app.include_router(job_router)
app.include_router(application_router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}
