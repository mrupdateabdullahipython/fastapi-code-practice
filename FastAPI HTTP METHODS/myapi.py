from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI(title='Code exercise',
              description='To impliment learning experience',
              version='2.00')

class CreateStudent(BaseModel):
    name:str
    id:int
    course:str

class UpdateStudent(BaseModel):
    name:str | None = None
    id:int | None = None
    course:str | None = None


students = []

@app.get("/")
def indx():
    return {'message':'student created successfully!'}


@app.post("/create-student",status_code=201)
def create_student(student:CreateStudent):
    students.append(student.model_dump())
    return {'message':'student created successfully!',
            'student':student.model_dump()}


@app.get("/get-students")
def get_student():
    return {'student':students}


@app.put("/update-student/{student_index}")
def update_student(student_index:int,student:CreateStudent):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='Student does not exists!')
    students[student_index] = student.model_dump()
    return {'message':'students updated successfully!',
            'student':students[student_index]}


@app.patch("/patch-student/{student_index}")
def patch_student(student_index:int,student:UpdateStudent):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='student not exists')
    update_data = student.model_dump(exclude_unset=True)
    students[student_index].update(update_data)
    return {'message':'student updated successfully!',
            'student':students[student_index]}



@app.delete("/delete-student/{student_index}")
def delete_student(student_index:int):
    if student_index < 0 or student_index >= len(students):
        raise HTTPException(status_code=404,detail='student not exists')
    deleted_student = students.pop(student_index)
    return {'message':'student deleted successfully!',
            'deleted':deleted_student}

    