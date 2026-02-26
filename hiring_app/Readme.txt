===========================================================
  HIRING APPLICATION BACKEND  — Enterprise Architecture
===========================================================

FOLDER STRUCTURE
----------------
hiring_app/
├── app/
│   ├── main.py                  ← FastAPI entry-point
│   ├── requirements.txt
│   ├── core/
│   │   ├── config.py            ← Settings (env vars)
│   │   ├── db.py                ← Engine, SessionLocal, Base, get_db
│   │   └── logger.py            ← Centralised logger
│   ├── models/
│   │   ├── base.py
│   │   ├── user_model.py        ← User ORM model
│   │   ├── job_model.py         ← Job ORM model
│   │   └── application_model.py ← Application ORM model
│   ├── schemas/
│   │   ├── users.py             ← UserCreate / UserUpdate / UserResponse
│   │   ├── job.py               ← JobCreate / JobUpdate / JobResponse
│   │   └── application.py       ← ApplicationCreate / ApplicationUpdate / ApplicationResponse
│   ├── repositories/
│   │   ├── user.py              ← UserRepository
│   │   ├── job.py               ← JobRepository
│   │   └── application.py       ← ApplicationRepository
│   ├── services/
│   │   ├── user_service.py      ← UserService (business logic)
│   │   ├── job_service.py       ← JobService
│   │   └── application_service.py ← ApplicationService
│   ├── controller/
│   │   ├── user_controller.py   ← /users router
│   │   ├── job_controller.py    ← /jobs router
│   │   └── application_controller.py ← /applications router
│   ├── middleware/
│   │   ├── cors.py              ← CORS middleware
│   │   └── logging.py           ← Request/response logging middleware
│   └── exceptions/
│       ├── custom_exceptions.py ← Domain exception classes
│       └── exception_handlers.py← Central handler registration
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
├── alembic.ini
└── .env

ARCHITECTURE FLOW
-----------------
Client → Controller → Service → Repository → PostgreSQL

LAYER RESPONSIBILITIES
----------------------
Controller   HTTP routing, path/query params, dependency injection
Service      Business logic, validation, transaction management
Repository   Raw DB operations (CRUD)
Models       SQLAlchemy ORM schema definitions
Schemas      Pydantic request/response validation
Core         DB config, logger, settings
Middleware   CORS, request/response logging
Exceptions   Custom domain errors + central handlers

DATABASE TABLES
---------------
users        id, name, email (unique), role, hashed_password
jobs         id, title (unique), description, salary, company_id
applications id, user_id (FK→users), job_id (FK→jobs), status

RELATIONSHIPS
-------------
User 1 ──── * Application * ──── 1 Job

API ENDPOINTS
-------------
POST   /users                            Create user
GET    /users                            List users (?skip=0&limit=10)
GET    /users/{user_id}                  Get user by id
PUT    /users/{user_id}                  Update user
DELETE /users/{user_id}                  Delete user
GET    /users/{user_id}/applications     User's applications

POST   /jobs                             Create job
GET    /jobs                             List jobs (?skip=0&limit=10)
GET    /jobs/{job_id}                    Get job by id
PUT    /jobs/{job_id}                    Update job
DELETE /jobs/{job_id}                    Delete job

POST   /applications                     Apply for job
GET    /applications                     List all applications
GET    /applications/{id}                Get application by id
PUT    /applications/{id}/status         Update application status

SETUP INSTRUCTIONS
------------------
1. Create PostgreSQL database:
   CREATE DATABASE hiringdb;

2. Set environment variables in .env:
   DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

3. Install dependencies:
   pip install -r app/requirements.txt

4. Run database migrations:
   alembic revision --autogenerate -m "initial schema"
   alembic upgrade head

5. Start the server (from hiring_app/ directory):
   uvicorn app.main:app --reload

6. Open API docs:
   http://localhost:8000/docs

SAMPLE REQUESTS
---------------
# Create a job
POST /jobs
{
  "title": "Backend Developer",
  "description": "FastAPI + PostgreSQL",
  "salary": 120000,
  "company_id": 1
}

# Paginated job list
GET /jobs?skip=0&limit=5

# Apply for a job
POST /applications
{
  "user_id": 1,
  "job_id": 1
}

# Update application status
PUT /applications/1/status
{
  "status": "shortlisted"
}
