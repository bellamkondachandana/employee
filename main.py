from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import crud
from database import engine, get_db
from schemas import StudentCreate

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/insert")
def insert(student: StudentCreate, db: Session = Depends(get_db)):
    return crud.insert_student(db, student)


@app.get("/getAll")
def get_all(db: Session = Depends(get_db)):
    return crud.get_all_students(db)


@app.get("/getOne/{sid}")
def get_one(sid: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, sid)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student