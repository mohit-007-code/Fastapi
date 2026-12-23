from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.models import Student
from app.database import engine, get_db, Base
# from schemas import StudentCreate

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/students")
def get_student(db: Session= Depends(get_db)):
    return db.query(Student).all()  # select * from students

