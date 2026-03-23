# Section 8: Docker + Deployment Basics

## Files

- `main.py`
- `requirements.txt`
- `Dockerfile`
- `.dockerignore`
- `answers.txt`

## Build Docker image

```bash
docker build -t student-api .
```

## Run Docker container

```bash
docker run -d -p 8000:8000 --name student-api-container student-api
```

## Test in browser

```bash
http://127.0.0.1:8000
```
