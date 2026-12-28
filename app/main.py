from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .models import Student
from .database import engine, get_db, Base
from .schemas import StudentCreate


app = FastAPI()


# Create tables
Base.metadata.create_all(bind=engine)

@app.get("/students")
def get_students(db: Session = Depends(get_db)):

    return db.query(Student).all()


# CREATE STUDENT
@app.post("/students")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = Student(
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# GET ALL STUDENTS


# GET STUDENT BY ID
@app.get("/students/{student_id}")
def get_by_id(student_id: int, db: Session=Depends(get_db)):
    student = db.query(Student).filter(Student.id==student_id).first()
    if not student:
        raise HTTPException(status_code=404,detail="student is not available")
    return student