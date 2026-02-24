# Event Management API — Complete Guide

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Folder Structure](#2-folder-structure)
3. [How the Request Flows (Step by Step)](#3-how-the-request-flows-step-by-step)
4. [Layer-by-Layer Explanation](#4-layer-by-layer-explanation)
   - [4.1 Entry Point — main.py](#41-entry-point--mainpy)
   - [4.2 Schemas (Validation Layer)](#42-schemas-validation-layer)
   - [4.3 Controllers (Route Layer)](#43-controllers-route-layer)
   - [4.4 Dependencies (Dependency Injection)](#44-dependencies-dependency-injection)
   - [4.5 Services (Business Logic Layer)](#45-services-business-logic-layer)
   - [4.6 Repositories (Data Access Layer)](#46-repositories-data-access-layer)
   - [4.7 Core — db.py (In-Memory Database)](#47-core--dbpy-in-memory-database)
   - [4.8 Middleware](#48-middleware)
5. [Complete Request Flow Example](#5-complete-request-flow-example)
6. [Key Concepts Explained](#6-key-concepts-explained)
7. [API Endpoints Summary](#7-api-endpoints-summary)
8. [How to Run](#8-how-to-run)

---

## 1. Project Overview

This is a **FastAPI** REST API for managing events and participants. It uses:

- **FastAPI** — web framework for building the API
- **Pydantic** — data validation (schemas)
- **Uvicorn** — ASGI server to run the app
- **In-memory dictionaries** — as a simple database (no real DB)

The architecture follows a **layered pattern**:

```
Client Request
     ↓
  Controller  (receives the request, returns response)
     ↓
   Service    (business logic & rules)
     ↓
  Repository  (reads/writes data)
     ↓
   Database   (in-memory dicts)
```

---

## 2. Folder Structure

```
event_management_api/
│
├── app/
│   ├── main.py                          ← App entry point
│   │
│   ├── core/
│   │   └── db.py                        ← In-memory database (dicts)
│   │
│   ├── schemas/
│   │   ├── event_schema.py              ← Pydantic models for Event
│   │   └── participant_schema.py        ← Pydantic models for Participant
│   │
│   ├── controllers/
│   │   ├── event_controller.py          ← Event API routes
│   │   └── participant_controller.py    ← Participant API routes
│   │
│   ├── dependencies/
│   │   └── service_dependencies.py      ← Creates service & repo instances
│   │
│   ├── services/
│   │   ├── event_services.py            ← Event business logic
│   │   └── participant_service.py       ← Participant business logic
│   │
│   ├── repositories/
│   │   ├── event_repository.py          ← Event data access
│   │   └── participant_repository.py    ← Participant data access
│   │
│   └── middleware/
│       └── cors_middleware.py           ← CORS configuration
│
└── requirements.txt
```

**Read order** (learn in this sequence):
1. `core/db.py` → understand the data storage
2. `schemas/` → understand what data looks like
3. `repositories/` → understand how data is saved/fetched
4. `services/` → understand business rules
5. `dependencies/` → understand how things are wired together
6. `controllers/` → understand how HTTP routes work
7. `middleware/` → understand CORS
8. `main.py` → understand how everything starts

---

## 3. How the Request Flows (Step by Step)

When a client sends `POST /events` with body `{"name": "Tech Conf", "location": "Chennai", "capacity": 100}`:

```
Step 1: Client sends HTTP POST to /events
            ↓
Step 2: FastAPI matches the URL to event_controller.py → create_event()
            ↓
Step 3: FastAPI validates the request body using EventCreate schema (Pydantic)
        - Is "name" at least 3 chars? ✓
        - Is "location" at least 2 chars? ✓
        - Is "capacity" > 0? ✓
        (If validation fails, FastAPI auto-returns 422 error)
            ↓
Step 4: Depends(get_event_service) runs → creates EventService with EventRepository
            ↓
Step 5: Controller calls service.create_event(event.model_dump())
        - model_dump() converts Pydantic object → plain dict
        - dict = {"name": "Tech Conf", "location": "Chennai", "capacity": 100}
            ↓
Step 6: EventService checks business rules:
        - Does an event with this name already exist? If yes → raise ValueError
            ↓
Step 7: EventService calls repository.create(event_data)
            ↓
Step 8: EventRepository:
        - Gets current event_id_counter (e.g., 1)
        - Adds "id": 1 to the dict
        - Stores it in events_db[1] = {...}
        - Increments counter to 2
        - Returns the dict
            ↓
Step 9: Response goes back through Service → Controller → Client
        - FastAPI serializes it using EventResponse schema
        - Client gets: {"id": 1, "name": "Tech Conf", "location": "Chennai", "capacity": 100}
```

---

## 4. Layer-by-Layer Explanation

### 4.1 Entry Point — `main.py`

```python
from fastapi import FastAPI
from app.controllers import event_controller, participant_controller
from app.middleware.cors_middleware import add_cors_middleware

app = FastAPI()

add_cors_middleware(app)

app.include_router(event_controller.router)
app.include_router(participant_controller.router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to the Event Management API!"}
```

**What happens here:**
1. `FastAPI()` — creates the application instance
2. `add_cors_middleware(app)` — enables Cross-Origin requests (so browsers can call this API)
3. `app.include_router(...)` — registers all the routes from controllers
4. `@app.get("/")` — a simple root endpoint to test if API is alive

**Think of `main.py` as the reception desk** — it sets everything up and directs requests to the right department (controller).

---

### 4.2 Schemas (Validation Layer)

Schemas define **what data should look like**. FastAPI uses Pydantic models for this.

#### `schemas/event_schema.py`

```python
from pydantic import BaseModel, Field

class EventBase(BaseModel):
    name: str = Field(..., min_length=3)
    location: str = Field(..., min_length=2)
    capacity: int = Field(..., gt=0)

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int

    class Config:
        from_attributes = True
```

**Breaking it down:**

| Class | Purpose |
|-------|---------|
| `EventBase` | Shared fields — name, location, capacity |
| `EventCreate` | Used for **input** (POST request body). Same as Base. |
| `EventResponse` | Used for **output** (response). Adds `id` field. |

**`Field(...)` explained:**
- `...` means the field is **required**
- `min_length=3` means string must be at least 3 characters
- `gt=0` means integer must be greater than 0

**Why 3 separate classes?**
- `EventCreate` = what the client **sends** (no `id`, because we generate it)
- `EventResponse` = what the client **receives** (has `id`)
- `EventBase` = avoids repeating shared fields

**`from_attributes = True`** — allows Pydantic to read data from object attributes, not just dicts.

#### `schemas/participant_schema.py`

```python
from pydantic import BaseModel, EmailStr, Field

class ParticipantBase(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr = Field(...)
    event_id: int = Field(..., gt=0)

class ParticipantCreate(ParticipantBase):
    pass

class ParticipantResponse(ParticipantBase):
    id: int

    class Config:
        from_attributes = True
```

Same pattern. `EmailStr` is a special Pydantic type that **validates email format** automatically. If someone sends `"not-an-email"`, Pydantic returns a 422 error.

---

### 4.3 Controllers (Route Layer)

Controllers define the **API endpoints** (URLs). They receive requests, call services, and return responses.

#### `controllers/event_controller.py`

```python
from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.schemas.event_schema import EventCreate, EventResponse
from app.services.event_services import EventService
from app.dependencies.service_dependencies import get_event_service

router = APIRouter(prefix="/events", tags=["Events"])

@router.post("", response_model=EventResponse, status_code=201)
def create_event(
    event: EventCreate,
    service: EventService = Depends(get_event_service)
):
    try:
        return service.create_event(event.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**Key concepts:**

| Concept | Explanation |
|---------|-------------|
| `APIRouter(prefix="/events")` | All routes in this file start with `/events` |
| `tags=["Events"]` | Groups these endpoints in Swagger docs |
| `response_model=EventResponse` | FastAPI uses this to shape the JSON response |
| `status_code=201` | Returns 201 Created on success |
| `Depends(get_event_service)` | **Dependency Injection** — FastAPI calls `get_event_service()` and passes the result as `service` |
| `event.model_dump()` | Converts Pydantic object → dict: `{"name": "...", "location": "...", "capacity": ...}` |
| `HTTPException` | Returns an error response (400, 404, etc.) |

**The controller does NOT contain business logic.** It only:
1. Receives the request
2. Passes it to the service
3. Handles errors
4. Returns the response

#### `controllers/participant_controller.py`

Same pattern — receives participant data, calls `ParticipantService`, handles errors.

---

### 4.4 Dependencies (Dependency Injection)

#### `dependencies/service_dependencies.py`

```python
from app.repositories.event_repository import EventRepository
from app.repositories.participant_repository import ParticipantRepository
from app.services.event_services import EventService
from app.services.participant_service import ParticipantService

event_repository = EventRepository()
participant_repository = ParticipantRepository()

def get_event_service() -> EventService:
    return EventService(event_repository=event_repository)

def get_participant_service() -> ParticipantService:
    return ParticipantService(
        participant_repository=participant_repository,
        event_repository=event_repository
    )
```

**What this does:**
1. Creates **one** `EventRepository` and **one** `ParticipantRepository` (shared across all requests)
2. `get_event_service()` — builds an `EventService` with the repository injected
3. `get_participant_service()` — builds a `ParticipantService` with **both** repositories (because it needs to check events AND participants)

**Why Dependency Injection?**
- The controller doesn't need to know **how** to create a service
- Easy to swap implementations (e.g., switch from in-memory to a real database)
- Easy to test (you can inject mock repositories)

**How `Depends()` works:**
```python
def create_event(service: EventService = Depends(get_event_service)):
```
When FastAPI sees `Depends(get_event_service)`, it:
1. Calls `get_event_service()`
2. Gets back an `EventService` instance
3. Passes it as the `service` parameter

---

### 4.5 Services (Business Logic Layer)

Services contain **business rules** — the "brain" of the application.

#### `services/event_services.py`

```python
from app.repositories.event_repository import EventRepository

class EventService:
    def __init__(self, event_repository: EventRepository):
        self.event_repository = event_repository

    def create_event(self, event_data: dict) -> dict:
        existing_event = self.event_repository.get_by_name(event_data["name"])
        if existing_event:
            raise ValueError(f"An event with the name '{event_data['name']}' already exists.")
        return self.event_repository.create(event_data)

    def get_all_events(self) -> list:
        return self.event_repository.get_all()

    def get_event_by_id(self, event_id: int) -> dict:
        event = self.event_repository.get_by_id(event_id)
        if not event:
            raise ValueError(f"Event with ID {event_id} not found.")
        return event

    def get_events_by_location(self, location: str) -> list:
        return self.event_repository.get_by_location(location)
```

**Business rules enforced:**
- ❌ Cannot create two events with the same name
- ❌ Cannot get an event that doesn't exist (raises error)

**The service does NOT know about HTTP**, it just raises `ValueError`. The controller converts that to an `HTTPException`.

#### `services/participant_service.py`

```python
class ParticipantService:
    def __init__(self, participant_repository, event_repository):
        self.participant_repository = participant_repository
        self.event_repository = event_repository

    def register_participant(self, participant_data: dict) -> dict:
        event_id = participant_data["event_id"]

        event = self.event_repository.get_by_id(event_id)
        if not event:
            raise ValueError(f"Event with ID {event_id} does not exist.")

        existing = self.participant_repository.get_by_email(participant_data["email"])
        if existing:
            raise ValueError(f"Email '{participant_data['email']}' is already registered.")

        count = self.participant_repository.count_by_event(event_id)
        if count >= event["capacity"]:
            raise ValueError(f"Event '{event['name']}' has reached max capacity.")

        return self.participant_repository.create(participant_data)
```

**Business rules enforced:**
1. ❌ Event must exist before registering a participant
2. ❌ Same email cannot register twice
3. ❌ Cannot register if event is at full capacity

Notice it needs **both** repositories — it checks event data AND participant data.

---

### 4.6 Repositories (Data Access Layer)

Repositories handle **reading and writing data**. They talk directly to the database.

#### `repositories/event_repository.py`

```python
import app.core.db as db
from typing import List, Optional

class EventRepository:
    def create(self, event_data: dict) -> dict:
        event_id = db.event_id_counter
        event_data["id"] = event_id
        db.events_db[event_id] = event_data
        db.event_id_counter += 1
        return event_data

    def get_all(self) -> List[dict]:
        return list(db.events_db.values())

    def get_by_id(self, event_id: int) -> Optional[dict]:
        return db.events_db.get(event_id)

    def get_by_location(self, location: str) -> List[dict]:
        return [
            event for event in db.events_db.values()
            if event["location"].lower() == location.lower()
        ]

    def get_by_name(self, name: str) -> Optional[dict]:
        for event in db.events_db.values():
            if event["name"].lower() == name.lower():
                return event
        return None
```

**What each method does:**

| Method | Purpose |
|--------|---------|
| `create()` | Assigns an ID, saves to dict, increments counter |
| `get_all()` | Returns all events as a list |
| `get_by_id()` | Returns one event or `None` |
| `get_by_location()` | Filters events by location (case-insensitive) |
| `get_by_name()` | Finds an event by name (used for duplicate check) |

**The repository does NOT know about business rules.** It just stores and retrieves data.

---

### 4.7 Core — `db.py` (In-Memory Database)

```python
events_db = {}
participants_db = {}
event_id_counter = 1
participant_id_counter = 1
```

This is a **fake database** using Python dictionaries:
- `events_db` stores events like `{1: {"id": 1, "name": "...", ...}, 2: {...}}`
- `participants_db` stores participants the same way
- Counters act as auto-incrementing IDs

⚠️ **Data is lost when the server restarts** because it's stored in memory.

---

### 4.8 Middleware

#### `middleware/cors_middleware.py`

```python
from fastapi.middleware.cors import CORSMiddleware

def add_cors_middleware(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
```

**CORS (Cross-Origin Resource Sharing)** — when a frontend (e.g., React on `localhost:3000`) tries to call this API (on `localhost:8000`), the browser blocks it by default. CORS middleware tells the browser: "It's OK, allow this request."

- `allow_origins=["*"]` — allow requests from any domain
- `allow_methods=["*"]` — allow GET, POST, PUT, DELETE, etc.
- `allow_headers=["*"]` — allow any HTTP headers

---

## 5. Complete Request Flow Example

### Creating an Event

```
POST /events
Body: {"name": "Tech Conf", "location": "Chennai", "capacity": 50}
```

```
1. FastAPI receives request
2. Matches URL "/events" + POST → event_controller.create_event()
3. Pydantic validates body using EventCreate schema ✓
4. Depends(get_event_service) creates EventService(event_repository)
5. Controller calls: service.create_event({"name": "Tech Conf", "location": "Chennai", "capacity": 50})
6. Service checks: does "Tech Conf" already exist? → No
7. Service calls: repository.create(event_data)
8. Repository: assigns id=1, stores in events_db, returns dict
9. Controller returns the dict
10. FastAPI serializes using EventResponse → {"id": 1, "name": "Tech Conf", "location": "Chennai", "capacity": 50}
11. Client gets 201 Created with JSON body
```

### Registering a Participant

```
POST /participants
Body: {"name": "Thava", "email": "thava@email.com", "event_id": 1}
```

```
1. FastAPI receives request
2. Matches URL "/participants" + POST → participant_controller.register_participant()
3. Pydantic validates body using ParticipantCreate schema ✓
   - EmailStr validates "thava@email.com" is a real email format ✓
4. Depends(get_participant_service) creates ParticipantService(participant_repo, event_repo)
5. Controller calls: service.register_participant({...})
6. Service checks:
   a. Does event_id=1 exist? → Yes ✓
   b. Is "thava@email.com" already registered? → No ✓
   c. Is event at capacity? → 1/50, No ✓
7. Service calls: participant_repository.create(participant_data)
8. Repository: assigns id=1, stores in participants_db, returns dict
9. Response: {"id": 1, "name": "Thava", "email": "thava@email.com", "event_id": 1}
```

---

## 6. Key Concepts Explained

### What is `Depends()`?
Dependency Injection. Instead of creating objects inside your function, FastAPI creates them **for you** and passes them in.

```python
# WITHOUT Depends — bad, tightly coupled
def create_event(event: EventCreate):
    repo = EventRepository()
    service = EventService(repo)
    return service.create_event(event.model_dump())

# WITH Depends — good, loosely coupled
def create_event(event: EventCreate, service: EventService = Depends(get_event_service)):
    return service.create_event(event.model_dump())
```

### What is `model_dump()`?
Converts a Pydantic model object into a plain Python dictionary.

```python
event = EventCreate(name="Conf", location="NYC", capacity=100)
event.model_dump()  # → {"name": "Conf", "location": "NYC", "capacity": 100}
```

### What is `response_model`?
Tells FastAPI how to shape the response JSON. It will only include fields defined in that model.

```python
@router.post("", response_model=EventResponse)
```
Even if the dict has extra fields, FastAPI will only return `id`, `name`, `location`, `capacity`.

### What is `APIRouter`?
Like a mini-FastAPI app. You define routes on a router, then attach the router to the main app.

```python
router = APIRouter(prefix="/events")  # all routes start with /events

@router.post("")   # actual URL: POST /events
@router.get("")    # actual URL: GET /events
@router.get("/{event_id}")  # actual URL: GET /events/1
```

### Why Separate Layers?
| Layer | Responsibility | Knows about HTTP? |
|-------|---------------|-------------------|
| Controller | Routes, request/response handling | ✅ Yes |
| Service | Business rules & logic | ❌ No |
| Repository | Data storage & retrieval | ❌ No |

This separation makes the code **testable**, **maintainable**, and **easy to change**.

---

## 7. API Endpoints Summary

| Method | URL | Description | Success | Error |
|--------|-----|-------------|---------|-------|
| `GET` | `/` | Health check | 200 | — |
| `POST` | `/events` | Create an event | 201 | 400 (duplicate name) |
| `GET` | `/events` | List all events | 200 | — |
| `GET` | `/events?location=Chennai` | Filter events by location | 200 | — |
| `GET` | `/events/{id}` | Get one event | 200 | 404 (not found) |
| `POST` | `/participants` | Register a participant | 201 | 400 (various) |
| `GET` | `/participants/{id}` | Get one participant | 200 | 404 (not found) |

---

## 8. How to Run

```bash
# 1. Navigate to the project folder
cd event_management_api

# 2. Activate virtual environment
.\app\new\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn app.main:app --reload

# 5. Open Swagger docs in browser
# http://127.0.0.1:8000/docs
```

`--reload` makes the server auto-restart when you save file changes.

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────┐
│                    CLIENT (Browser/Postman)          │
│                  sends HTTP request                  │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│                   main.py (FastAPI App)              │
│          - Sets up middleware (CORS)                 │
│          - Registers routers (controllers)           │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│              SCHEMAS (Pydantic Models)               │
│          - Validates incoming request data           │
│          - Shapes outgoing response data             │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│              CONTROLLERS (APIRouter)                 │
│          - Defines URL endpoints                     │
│          - Calls services via Depends()              │
│          - Converts errors to HTTP responses         │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│             DEPENDENCIES (service_dependencies.py)   │
│          - Creates repository instances              │
│          - Creates service instances                 │
│          - Wires everything together                 │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│              SERVICES (Business Logic)               │
│          - Enforces business rules                   │
│          - Raises ValueError on violations           │
│          - Calls repository methods                  │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│              REPOSITORIES (Data Access)              │
│          - CRUD operations on the database           │
│          - Generates IDs                             │
│          - Filters & searches data                   │
└─────────────────────┬───────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────────────┐
│              DATABASE (core/db.py)                   │
│          - In-memory Python dictionaries             │
│          - events_db = {}                            │
│          - participants_db = {}                      │
└─────────────────────────────────────────────────────┘
```
