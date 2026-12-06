from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI(title='HTTP method',
              description='Complete exercise on HTTP methods',
              version='2.00')
class CreateStudent(BaseModel):
    name:str
    age:int
    gender:str
    course:str
    department:str
    email:str
    level:int
    year:int
    gpa:float
    active_status:bool

class UpdateStudent(BaseModel):
    name:str|None = None
    age:int|None = None
    gender:str|None = None
    course:str|None = None
    department:str|None = None
    email:str|None = None
    level:int|None = None
    year:int|None = None
    gpa:float|None = None
    active_status:bool|None = None
        

students = []

@app.get("/")
def index():
    return {'message':'Welcome HTTP Method central server!'}

@app.post("/create-update",status_code=201)
def create_student(student:CreateStudent):
    students.append(student.model_dump())
    return {'message':'student created successfully!',
            'student':student.model_dump()}


@app.get("/get-students")
def get_students():
    return {'student':students}


@app.put("/update-student/{stuent_index}")
def update_students(student_index:int, student:CreateStudent):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='student not found!')
    students[student_index] = student.model_dump()
    return {'message':'student updated successfully!',
            'student':students[student_index]}

@app.patch("/update-student/{student_index}")
def update_student(student_index:int,student:UpdateStudent):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='student not found!')
    student_update = student.model_dump(exclude_unset=True)
    students[student_index].update(student_update)
    return {'message':'student updated successfully!',
            'student':students[student_index]}


@app.delete("/delete-student/{student_index}")
def delete_student(student_index:int):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='student not exists')
    deleted_student  = students.pop(student_index)
    return {'message':'student deleted successfully!',
            'student':deleted_student}