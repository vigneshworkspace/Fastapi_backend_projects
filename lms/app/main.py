"""
Learning Management System (LMS) – Course Enrollment Platform
Entry point for the FastAPI application.
"""

from fastapi import FastAPI

from app.controllers.course_controller import router as course_router
from app.controllers.enrollment_controller import router as enrollment_router
from app.controllers.student_controller import router as student_router
from app.middleware.cors import add_cors_middleware

app = FastAPI(
    title="Learning Management System",
    description="API for managing Courses, Students, and Enrollments",
    version="1.0.0",
)

# Register middleware
add_cors_middleware(app)

# Include routers
app.include_router(student_router)
app.include_router(course_router)
app.include_router(enrollment_router)


@app.get("/", tags=["Root"])
def root():
    """Health check endpoint."""
    return {"message": "Welcome to the Learning Management System API"}
