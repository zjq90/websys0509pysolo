from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/", response_model=schemas.StudentResponse)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    db_student = db.query(models.Student).filter(models.Student.student_no == student.student_no).first()
    if db_student:
        raise HTTPException(status_code=400, detail="学号已存在")

    db_user = db.query(models.User).filter(models.User.id == student.user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")

    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.get("/", response_model=List[schemas.StudentResponse])
def read_students(
    skip: int = 0,
    limit: int = 100,
    department_id: int = None,
    grade: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Student)
    if department_id:
        query = query.filter(models.Student.department_id == department_id)
    if grade:
        query = query.filter(models.Student.grade == grade)
    students = query.offset(skip).limit(limit).all()
    return students


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return student


@router.get("/my/info", response_model=schemas.StudentResponse)
def read_my_info(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return student


@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student_update: schemas.StudentUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN, models.UserRole.TEACHER))
):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="学生不存在")

    for key, value in student_update.dict(exclude_unset=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN))
):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="学生不存在")

    db.delete(student)
    db.commit()
    return {"message": "删除成功"}
