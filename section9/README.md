# Section 9: CI/CD + GitHub Actions

This section contains a simple GitHub Actions workflow.

## Task covered

- Run tests on every push

## Workflow file

- `.github/workflows/python-tests.yml`

## What it does

On every `push`, GitHub Actions will:

1. Checkout the code
2. Install Python
3. Install dependencies from `section7/requirements.txt`
4. Run tests using `python -m pytest section7`
