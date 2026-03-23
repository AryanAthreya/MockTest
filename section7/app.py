from typing import List

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI(title="Section 7 Test API")


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    age: int = Field(..., ge=1, le=100)
    course: str = Field(..., min_length=2, max_length=100)


class Student(StudentCreate):
    id: int


students: List[Student] = []
next_id = 1


def reset_data():
    global next_id
    students.clear()
    next_id = 1


@app.get("/students", response_model=List[Student])
def get_students():
    return students


@app.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED)
def add_student(student_data: StudentCreate):
    global next_id

    new_student = Student(id=next_id, **student_data.model_dump())
    students.append(new_student)
    next_id += 1
    return new_student


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
