from pydantic import BaseModel, Field
from fastapi import FastAPI , HTTPException

app = FastAPI()

stud = [] #dummy data base

class Student(BaseModel):
    id: int
    name: str 
    age: int
    fees: float

@app.get("/")
def get_student():
    return {
        "students_data" : stud
    }

@app.post("/students")
def create_student(state: Student):
    for s in stud:
        if s["id"] == state.id:
            raise HTTPException(status_code=400, detail="student already exists")
    stud.append(state.model_dump())

    return {
        "status" : "Student add successfuly",
        "details": state
    }


# def check(state: Student):
#     print(state.id)
#     print(state.name)
#     print(state.age)
#     print(state.fees)

# obj = Student(id=1, name="mohit", age=10, fees=120)
# check(obj)