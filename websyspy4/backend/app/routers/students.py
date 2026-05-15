from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter(prefix="/students", tags=["学生管理"])


@router.post("/", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_student = crud.get_student_by_student_id(db, student_id=student.student_id)
    if db_student:
        raise HTTPException(status_code=400, detail="学号已存在")
    return crud.create_student(db=db, student=student)


@router.get("/", response_model=List[schemas.StudentResponse])
def read_students(skip: int = 0, limit: int = 100, dept_id: int = None, grade: str = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    students = crud.get_students(db, skip=skip, limit=limit, dept_id=dept_id, grade=grade)
    return students


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return db_student


@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student_update: schemas.StudentUpdate, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    db_student = crud.update_student(db, student_id=student_id, student_update=student_update)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return db_student


@router.delete("/{student_id}", response_model=schemas.StudentResponse)
def delete_student(student_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_student = crud.delete_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return db_student


@router.get("/{student_id}/supervisor", response_model=schemas.SupervisorResponse)
def read_student_supervisor(student_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    supervisions = crud.get_supervisions(db, student_id=student_id, status="active")
    if not supervisions:
        raise HTTPException(status_code=404, detail="该学生尚无导师")
    return supervisions[0].supervisor
