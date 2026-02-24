# 📋 Loan Application & Approval Management System API

> A complete **FastAPI** backend project built with **Clean Architecture**.
> This guide is written for **FastAPI beginners** — every file, every line is explained.

---

## 📌 What Does This Project Do?

A fintech company wants to digitize its loan processing. This API lets you:

1. **Submit** a loan application (with applicant name, income, loan amount)
2. **View** a single application or all applications
3. **Approve** a pending loan (if it passes business rules)
4. **Reject** a pending loan

---

## 🏗️ Project Folder Structure (Complete Map)

```
lms/                              ← Project root
│
├── requirements.txt              ← Python packages needed (fastapi, uvicorn)
├── README.md                     ← This file — the full project guide
│
└── app/                          ← All application code lives here
    │
    ├── __init__.py               ← Makes "app" a Python package (empty file)
    ├── main.py                   ← 🚀 APPLICATION ENTRY POINT
    │
    ├── core/                     ← Application-wide configuration
    │   ├── __init__.py
    │   └── config.py             ← App title, description, version
    │
    ├── models/                   ← Data models (represent database tables)
    │   ├── __init__.py
    │   └── loan_model.py         ← LoanApplication class (id, name, income, amount, status)
    │
    ├── schemas/                  ← Pydantic models for request/response validation
    │   ├── __init__.py
    │   └── loan_schema.py        ← LoanCreate, LoanResponse, LoanListResponse, LoanStatusUpdate
    │
    ├── repositories/             ← Data access layer (CRUD operations only)
    │   ├── __init__.py
    │   └── loan_repository.py    ← create_loan, get_loan_by_id, get_all_loans, update_status
    │
    ├── services/                 ← Business logic layer (rules & validations)
    │   ├── __init__.py
    │   └── loan_service.py       ← submit, approve, reject + eligibility checks
    │
    ├── controllers/              ← API routes (HTTP endpoints)
    │   ├── __init__.py
    │   └── loan_controller.py    ← POST /loans, GET /loans, PUT /loans/{id}/approve, etc.
    │
    ├── dependencies/             ← Dependency Injection providers
    │   ├── __init__.py
    │   └── loan_dependency.py    ← Creates repository → injects into service
    │
    └── middleware/               ← Cross-cutting concerns
        ├── __init__.py
        └── cors.py               ← CORS configuration (allows frontend to call this API)
```

---

## 🔄 How the Layers Connect (Request Flow)

When a user sends an HTTP request, here is the exact path it takes:

```
Client (Browser / Postman / Frontend)
        │
        ▼
   main.py              ← FastAPI app receives the request
        │
        ▼
   loan_controller.py   ← Router matches the URL → calls the right function
        │
        ▼
   loan_dependency.py   ← FastAPI's Depends() creates a LoanService with a LoanRepository
        │
        ▼
   loan_service.py      ← Business logic runs (eligibility check, status validation)
        │
        ▼
   loan_repository.py   ← Reads/writes data from in-memory storage
        │
        ▼
   loan_model.py        ← The data object that gets created/returned
        │
        ▼
   loan_schema.py       ← Response is validated & formatted using Pydantic
        │
        ▼
   Client receives JSON response
```

---

## 📄 File-by-File Explanation

### 1️⃣ `app/main.py` — Application Entry Point

**What it does:** Creates the FastAPI app, registers middleware, and connects routes.

```python
from fastapi import FastAPI
from app.core.config import APP_TITLE, APP_DESCRIPTION, APP_VERSION
from app.controllers.loan_controller import router as loan_router
from app.middleware.cors import add_cors_middleware

app = FastAPI(
    title=APP_TITLE,              # Shows in Swagger UI title
    description=APP_DESCRIPTION,  # Shows in Swagger UI description
    version=APP_VERSION,          # Shows as API version
)

add_cors_middleware(app)          # Allow cross-origin requests
app.include_router(loan_router)  # Register all /loans routes
```

**Key FastAPI concepts:**
- `FastAPI()` → creates the application instance
- `app.include_router(router)` → connects a group of routes to the app
- This file has **NO business logic** — it only wires things together

---

### 2️⃣ `app/core/config.py` — Configuration

**What it does:** Stores app-wide settings in one place.

```python
APP_TITLE = "Loan Application & Approval Management System"
APP_DESCRIPTION = "API for managing loan applications, approvals, and rejections."
APP_VERSION = "1.0.0"
```

**Why a separate file?** If you later need environment variables (database URL, secret keys), they all go here. Keeps `main.py` clean.

---

### 3️⃣ `app/models/loan_model.py` — Data Model

**What it does:** Defines the shape of a **Loan Application** record (like a database table row).

```python
class LoanApplication:
    def __init__(self, id, applicant_name, income, loan_amount, status="PENDING"):
        self.id = id                        # Unique ID (auto-generated)
        self.applicant_name = applicant_name # "Rahul Kumar"
        self.income = income                 # 50000 (monthly income)
        self.loan_amount = loan_amount       # 200000 (requested loan)
        self.status = status                 # "PENDING" / "APPROVED" / "REJECTED"

    def to_dict(self):                       # Converts object → dictionary for JSON response
        return { "id": self.id, ... }
```

**Key concept:** This is a plain Python class. In real projects, you'd use an ORM like SQLAlchemy. Here we use in-memory storage to keep it simple.

---

### 4️⃣ `app/schemas/loan_schema.py` — Request & Response Validation

**What it does:** Uses **Pydantic** models to validate incoming JSON and format outgoing JSON.

| Schema | Purpose | Used In |
|--------|---------|---------|
| `LoanCreate` | Validates POST request body | `POST /loans` |
| `LoanResponse` | Formats full loan details (with income) | `POST /loans`, `GET /loans/{id}` |
| `LoanListResponse` | Formats loan list (without income) | `GET /loans` |
| `LoanStatusUpdate` | Formats approve/reject response | `PUT /loans/{id}/approve`, `PUT /loans/{id}/reject` |

```python
class LoanCreate(BaseModel):
    applicant_name: str = Field(..., min_length=1)  # Required, at least 1 character
    income: float = Field(..., gt=0)                 # Required, must be > 0
    loan_amount: float = Field(..., gt=0)            # Required, must be > 0
```

**Key FastAPI concepts:**
- `BaseModel` → Pydantic base class for data validation
- `Field(...)` → the `...` means "required" (no default value)
- `gt=0` → "greater than 0" validation
- `min_length=1` → at least 1 character
- If validation fails, FastAPI **automatically** returns a `422 Unprocessable Entity` error

---

### 5️⃣ `app/repositories/loan_repository.py` — Data Access Layer

**What it does:** Handles **all data storage operations**. Zero business logic.

| Method | What It Does |
|--------|-------------|
| `create_loan(name, income, amount)` | Creates a new loan record, auto-assigns ID, stores it |
| `get_loan_by_id(loan_id)` | Finds a loan by ID, returns `None` if not found |
| `get_all_loans()` | Returns all stored loans as a list |
| `update_status(loan_id, status)` | Changes status to "APPROVED" or "REJECTED" |

```python
class LoanRepository:
    def __init__(self):
        self._loans = {}       # Dictionary acting as our "database"  {1: LoanApplication, 2: ...}
        self._counter = 0      # Auto-incrementing ID counter
```

**Why a separate layer?** If you later switch from in-memory to a real database (PostgreSQL, MongoDB), you **only change this file**. Everything else stays the same.

---

### 6️⃣ `app/services/loan_service.py` — Business Logic Layer

**What it does:** Contains all the **business rules**. This is the brain of the application.

| Method | Business Rules Applied |
|--------|----------------------|
| `submit_application()` | If `loan_amount > income × 10` → auto-reject the application |
| `get_loan()` | If loan not found → raise `404 Not Found` |
| `get_all_loans()` | No rules, just returns everything |
| `approve_loan()` | ❶ Loan must exist ❷ Status must be "PENDING" ❸ Amount must be ≤ income × 10 |
| `reject_loan()` | ❶ Loan must exist ❷ Status must be "PENDING" |

**Business rules in detail:**

```
📏 ELIGIBILITY RULE:     loan_amount <= income × 10
   Example: Income = ₹50,000 → Max eligible loan = ₹5,00,000

🔒 STATUS TRANSITION RULE: Only PENDING → APPROVED or PENDING → REJECTED
   You CANNOT approve an already approved/rejected loan.
   You CANNOT reject an already approved/rejected loan.
```

**Key FastAPI concept — `HTTPException`:**
```python
raise HTTPException(status_code=400, detail="Only pending loans can be approved")
# This immediately sends a JSON error response: {"detail": "Only pending loans can be approved"}
```

---

### 7️⃣ `app/controllers/loan_controller.py` — API Routes

**What it does:** Defines the HTTP endpoints. Maps URLs to functions. **No business logic here.**

| HTTP Method | URL | Function | Status Code |
|------------|-----|----------|-------------|
| `POST` | `/loans/` | `submit_loan_application()` | `201 Created` |
| `GET` | `/loans/` | `get_all_loans()` | `200 OK` |
| `GET` | `/loans/{loan_id}` | `get_loan_by_id()` | `200 OK` |
| `PUT` | `/loans/{loan_id}/approve` | `approve_loan()` | `200 OK` |
| `PUT` | `/loans/{loan_id}/reject` | `reject_loan()` | `200 OK` |

**Key FastAPI concepts:**

```python
router = APIRouter(prefix="/loans", tags=["Loans"])
# prefix="/loans" → All routes in this file start with /loans
# tags=["Loans"]   → Groups these routes together in Swagger UI

@router.post("/", response_model=LoanResponse, status_code=status.HTTP_201_CREATED)
def submit_loan_application(
    loan_data: LoanCreate,                           # ← FastAPI reads JSON body & validates it
    service: LoanService = Depends(get_loan_service), # ← Dependency Injection (explained below)
):
```

- `response_model=LoanResponse` → FastAPI validates the response matches this schema
- `status_code=201` → Returns 201 instead of default 200
- `Depends(get_loan_service)` → FastAPI calls this function and injects the result

---

### 8️⃣ `app/dependencies/loan_dependency.py` — Dependency Injection

**What it does:** Creates and provides object instances to the controller.

```python
_loan_repository = LoanRepository()          # ONE shared instance (our "database")

def get_loan_service() -> LoanService:
    return LoanService(repository=_loan_repository)  # Service gets the repository
```

**Why Dependency Injection?**

```
WITHOUT DI:  Controller creates its own Service, which creates its own Repository
             → Tightly coupled, hard to test, hard to change

WITH DI:     Controller says "I need a Service" → FastAPI provides it via Depends()
             → Loosely coupled, easy to test (swap with mock), easy to change database
```

**How `Depends()` works in FastAPI:**
```python
# In controller:
def approve_loan(service: LoanService = Depends(get_loan_service)):
    # FastAPI automatically calls get_loan_service() before this function runs
    # and passes the result as the "service" parameter
```

---

### 9️⃣ `app/middleware/cors.py` — CORS Configuration

**What it does:** Allows web browsers to call this API from a different domain (e.g., a React frontend on `localhost:3000` calling this API on `localhost:8000`).

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Allow ALL origins (use specific domains in production)
    allow_credentials=True,    # Allow cookies
    allow_methods=["*"],       # Allow all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],       # Allow all headers
)
```

**Without CORS middleware:** Browsers would block frontend apps from calling your API.

---

## 🗄️ Data Model

```
┌──────────────────────────────────────────────────────┐
│                  LoanApplication                      │
├──────────────────┬───────────┬────────────────────────┤
│ Field            │ Type      │ Description            │
├──────────────────┼───────────┼────────────────────────┤
│ id               │ int       │ Unique ID (auto)       │
│ applicant_name   │ str       │ "Rahul Kumar"          │
│ income           │ float     │ Monthly income         │
│ loan_amount      │ float     │ Requested loan amount  │
│ status           │ str       │ PENDING/APPROVED/REJECTED │
└──────────────────┴───────────┴────────────────────────┘
```

**Status Transitions:**
```
                ┌──────────┐
    Submit ──► │ PENDING  │
                └────┬─────┘
                     │
            ┌────────┴────────┐
            ▼                 ▼
     ┌──────────┐      ┌──────────┐
     │ APPROVED │      │ REJECTED │
     └──────────┘      └──────────┘
     (No further changes allowed)
```

---

## 🚀 How to Run

### Step 1: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the server
```bash
uvicorn app.main:app --reload
```
- `app.main` → refers to `app/main.py`
- `:app` → the FastAPI instance variable named `app` inside that file
- `--reload` → auto-restart when you save a file (development only)

### Step 3: Open Swagger UI
Go to: **http://localhost:8000/docs**

This is an auto-generated interactive API documentation where you can test all endpoints.

---

## 🧪 API Testing Guide (with Examples)

### ✅ 1. Submit a Loan Application

```
POST http://localhost:8000/loans/
Content-Type: application/json

{
    "applicant_name": "Rahul Kumar",
    "income": 50000,
    "loan_amount": 200000
}
```

**Response (201 Created):**
```json
{
    "id": 1,
    "applicant_name": "Rahul Kumar",
    "income": 50000.0,
    "loan_amount": 200000.0,
    "status": "PENDING"
}
```

### ✅ 2. Get a Loan by ID

```
GET http://localhost:8000/loans/1
```

**Response (200 OK):**
```json
{
    "id": 1,
    "applicant_name": "Rahul Kumar",
    "income": 50000.0,
    "loan_amount": 200000.0,
    "status": "PENDING"
}
```

**If not found (404):**
```json
{ "detail": "Loan application not found" }
```

### ✅ 3. Get All Loans

```
GET http://localhost:8000/loans/
```

**Response (200 OK):**
```json
[
    { "id": 1, "applicant_name": "Rahul Kumar", "loan_amount": 200000.0, "status": "PENDING" },
    { "id": 2, "applicant_name": "Anita Sharma", "loan_amount": 300000.0, "status": "APPROVED" }
]
```

### ✅ 4. Approve a Loan

```
PUT http://localhost:8000/loans/1/approve
```

**Response (200 OK):**
```json
{ "message": "Loan approved successfully", "status": "APPROVED" }
```

**If already approved (400):**
```json
{ "detail": "Only pending loans can be approved" }
```

**If amount exceeds eligibility (400):**
```json
{ "detail": "Loan amount exceeds eligibility limit" }
```

### ✅ 5. Reject a Loan

```
PUT http://localhost:8000/loans/1/reject
```

**Response (200 OK):**
```json
{ "message": "Loan rejected", "status": "REJECTED" }
```

---

## 📊 HTTP Status Code Reference

| Scenario | Status Code | Meaning |
|----------|------------|---------|
| Loan created successfully | `201` | Created |
| Loan fetched / listed / approved / rejected | `200` | OK |
| Loan ID not found | `404` | Not Found |
| Business rule violated (already approved, exceeds limit) | `400` | Bad Request |
| Invalid input (missing field, wrong type) | `422` | Unprocessable Entity |

---

## 🔑 Key FastAPI Concepts Used in This Project

| Concept | Where Used | What It Does |
|---------|-----------|-------------|
| `FastAPI()` | `main.py` | Creates the application |
| `APIRouter` | `loan_controller.py` | Groups related routes together |
| `@router.get/post/put` | `loan_controller.py` | Decorators that define HTTP endpoints |
| `BaseModel` (Pydantic) | `loan_schema.py` | Auto-validates JSON input/output |
| `Field(...)` | `loan_schema.py` | Adds validation rules (min_length, gt) |
| `Depends()` | `loan_controller.py` | Dependency injection — auto-provides objects |
| `HTTPException` | `loan_service.py` | Returns error responses with status codes |
| `response_model` | `loan_controller.py` | Validates + documents the response format |
| `status_code` | `loan_controller.py` | Sets custom HTTP status code (e.g., 201) |
| `CORSMiddleware` | `cors.py` | Allows cross-origin requests from frontends |
| `include_router()` | `main.py` | Connects a router's routes to the app |
| `prefix="/loans"` | `loan_controller.py` | All routes in this router start with /loans |
| `tags=["Loans"]` | `loan_controller.py` | Groups routes in Swagger UI |
