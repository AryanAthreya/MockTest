import pytest
from fastapi.testclient import TestClient

from app import app, reset_data


@pytest.fixture
def client():
    reset_data()
    return TestClient(app)


def test_add_student_api(client):
    response = client.post(
        "/students",
        json={"name": "Rahul", "age": 21, "course": "AI"},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Rahul"
    assert response.json()["course"] == "AI"


def test_get_student_api(client):
    client.post(
        "/students",
        json={"name": "Neha", "age": 22, "course": "Python"},
    )

    response = client.get("/students/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Neha"
