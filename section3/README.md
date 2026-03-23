# Section 3: Database Integration

This section extends the student API using:

- FastAPI
- SQLite
- SQLAlchemy ORM

## Table

The `students` table contains:

- `id`
- `name`
- `age`
- `course`

## Endpoints

- `GET /students`
- `POST /students`
- `GET /students/{id}`
- `PUT /students/{id}`
- `DELETE /students/{id}`

## Filters

- `GET /students?course=AI`
- `GET /students?search=rah`

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Database file

When you run the project, SQLite creates:

```bash
students.db
```
