from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/", response_model=schemas.GradeResponse)
def create_grade(
    grade: schemas.GradeCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN, models.UserRole.TEACHER))
):
    existing_grade = db.query(models.Grade).filter(
        models.Grade.student_id == grade.student_id,
        models.Grade.course_id == grade.course_id,
        models.Grade.semester == grade.semester
    ).first()
    if existing_grade:
        raise HTTPException(status_code=400, detail="该学生此学期该课程成绩已存在")

    db_grade = models.Grade(**grade.dict(), status=models.GradeStatus.PENDING)
    db.add(db_grade)
    db.commit()
    db.refresh(db_grade)
    return db_grade


@router.get("/", response_model=List[schemas.GradeResponse])
def read_grades(
    skip: int = 0,
    limit: int = 100,
    student_id: int = None,
    course_id: int = None,
    semester: str = None,
    status: models.GradeStatus = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Grade).options(
        joinedload(models.Grade.course),
        joinedload(models.Grade.student).joinedload(models.Student.user)
    )
    if student_id:
        query = query.filter(models.Grade.student_id == student_id)
    if course_id:
        query = query.filter(models.Grade.course_id == course_id)
    if semester:
        query = query.filter(models.Grade.semester == semester)
    if status:
        query = query.filter(models.Grade.status == status)
    grades = query.offset(skip).limit(limit).all()
    return grades


@router.get("/my/grades", response_model=List[schemas.GradeResponse])
def read_my_grades(
    semester: str = None,
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")

    query = db.query(models.Grade).options(
        joinedload(models.Grade.course),
        joinedload(models.Grade.student).joinedload(models.Student.user)
    ).filter(models.Grade.student_id == student.id)
    if semester:
        query = query.filter(models.Grade.semester == semester)
    grades = query.all()
    return grades


@router.get("/{grade_id}", response_model=schemas.GradeResponse)
def read_grade(grade_id: int, db: Session = Depends(get_db)):
    grade = db.query(models.Grade).options(
        joinedload(models.Grade.course),
        joinedload(models.Grade.student).joinedload(models.Student.user)
    ).filter(models.Grade.id == grade_id).first()
    if grade is None:
        raise HTTPException(status_code=404, detail="成绩不存在")
    return grade


@router.put("/{grade_id}", response_model=schemas.GradeResponse)
def update_grade(
    grade_id: int,
    grade_update: schemas.GradeUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN, models.UserRole.TEACHER))
):
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if grade is None:
        raise HTTPException(status_code=404, detail="成绩不存在")

    if grade.status == models.GradeStatus.PUBLISHED:
        raise HTTPException(status_code=400, detail="成绩已发布，无法修改")

    for key, value in grade_update.dict(exclude_unset=True).items():
        setattr(grade, key, value)

    db.commit()
    db.refresh(grade)
    return grade


@router.post("/{grade_id}/confirm")
def confirm_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if grade is None:
        raise HTTPException(status_code=404, detail="成绩不存在")

    grade.status = models.GradeStatus.CONFIRMED
    db.commit()
    return {"message": "成绩已确认"}


@router.post("/{grade_id}/publish")
def publish_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if grade is None:
        raise HTTPException(status_code=404, detail="成绩不存在")

    grade.status = models.GradeStatus.PUBLISHED
    db.commit()
    return {"message": "成绩已发布"}


@router.delete("/{grade_id}")
def delete_grade(
    grade_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN))
):
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if grade is None:
        raise HTTPException(status_code=404, detail="成绩不存在")

    db.delete(grade)
    db.commit()
    return {"message": "删除成功"}
