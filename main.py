
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Student Validation API")


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=18, le=60)
    course: str = Field(min_length=2, max_length=50)


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    course: str


@app.post("/students", response_model=StudentResponse)
def create_student(student: Student):
    return {
        "id": 1,
        "name": student.name,
        "age": student.age,
        "course": student.course
    }
