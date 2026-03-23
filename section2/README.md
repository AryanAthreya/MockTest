# Section 2: API Testing + Git Workflow

## Postman

Import this file into Postman:

- `student_api_postman_collection.json`

### Included test cases

1. `GET /students`
2. `POST /students`
3. `GET /students/1`

Run the FastAPI server first from `section1`:

```bash
uvicorn main:app --reload
```

If you run the server from inside `section1`, use:

```bash
cd section1
uvicorn main:app --reload
```

Base URL used in Postman:

```bash
http://127.0.0.1:8000
```

## Git workflow

Basic commands used:

```bash
git init
git add .
git commit -m "Add section1 student API and section2 Postman tests"
git branch feature/api
git checkout feature/api
```

## Push to GitHub

After creating an empty GitHub repository, connect it with:

```bash
git remote add origin <your-github-repo-url>
git push -u origin feature/api
```
