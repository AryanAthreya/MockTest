# Student Management API

This is a simple FastAPI project for managing students.

## Features

- `GET /students` -> Get all students
- `POST /students` -> Add a new student
- `GET /students/{id}` -> Get one student by id
- `PUT /students/{id}` -> Update a student
- `DELETE /students/{id}` -> Delete a student
- `GET /students?course=AI` -> Filter students by course

## Validation

Each student must have:

- `name`
- `age`
- `course`

## Run the project

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Open in browser

Swagger UI:

```bash
http://127.0.0.1:8000/docs
```
