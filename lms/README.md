# Learning Management System (LMS) – Course Enrollment Platform

A FastAPI backend system that manages Courses, Students, and Course Enrollments following Clean Architecture principles.

## Features

- **Course Management** – Create, view, and list courses
- **Student Management** – Register and view students
- **Enrollment Management** – Enroll students in courses with duplicate prevention

## Project Structure

```
lms/
├── app/
│   ├── main.py                  # Entry point
│   ├── core/
│   │   └── db.py                # In-memory database
│   ├── models/
│   │   ├── student_model.py
│   │   ├── course_model.py
│   │   └── enrollment_model.py
│   ├── schemas/
│   │   ├── student_schema.py
│   │   ├── course_schema.py
│   │   └── enrollment_schema.py
│   ├── repositories/
│   │   ├── student_repository.py
│   │   ├── course_repository.py
│   │   └── enrollment_repository.py
│   ├── services/
│   │   ├── student_service.py
│   │   ├── course_service.py
│   │   └── enrollment_service.py
│   ├── controllers/
│   │   ├── student_controller.py
│   │   ├── course_controller.py
│   │   └── enrollment_controller.py
│   ├── dependencies/
│   │   └── dependencies.py
│   └── middleware/
│       └── cors.py
├── requirements.txt
└── README.md
```

## How to Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Documentation

After running, visit: [http://localhost:8000/docs](http://localhost:8000/docs)

## API Endpoints

### Courses
| Method | Endpoint           | Description        |
|--------|--------------------|--------------------|
| POST   | /courses           | Create a course    |
| GET    | /courses           | List all courses   |
| GET    | /courses/{id}      | Get course by ID   |

### Students
| Method | Endpoint           | Description          |
|--------|--------------------| ---------------------|
| POST   | /students          | Register a student   |
| GET    | /students/{id}     | Get student by ID    |

### Enrollments
| Method | Endpoint                          | Description                  |
|--------|-----------------------------------|------------------------------|
| POST   | /enrollments                      | Enroll student in course     |
| GET    | /enrollments                      | Get all enrollments          |
| GET    | /students/{id}/enrollments        | Get enrollments by student   |
| GET    | /courses/{id}/enrollments         | Get enrollments by course    |
