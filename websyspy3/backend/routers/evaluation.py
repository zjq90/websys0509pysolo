from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/", response_model=schemas.EvaluationResponse)
def create_evaluation(
    evaluation: schemas.EvaluationCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.TEACHER, models.UserRole.ADMIN))
):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == evaluation.teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="导师不存在")

    student = db.query(models.Student).filter(models.Student.id == evaluation.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    existing_eval = db.query(models.Evaluation).filter(
        models.Evaluation.teacher_id == evaluation.teacher_id,
        models.Evaluation.student_id == evaluation.student_id,
        models.Evaluation.semester == evaluation.semester
    ).first()
    if existing_eval:
        raise HTTPException(status_code=400, detail="该学期已存在该学生的评价")

    db_eval = models.Evaluation(**evaluation.dict())
    db.add(db_eval)
    db.commit()
    db.refresh(db_eval)
    return db_eval


@router.get("/", response_model=List[schemas.EvaluationResponse])
def read_evaluations(
    teacher_id: int = None,
    student_id: int = None,
    semester: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Evaluation).options(
        joinedload(models.Evaluation.student).joinedload(models.Student.user)
    )
    if teacher_id:
        query = query.filter(models.Evaluation.teacher_id == teacher_id)
    if student_id:
        query = query.filter(models.Evaluation.student_id == student_id)
    if semester:
        query = query.filter(models.Evaluation.semester == semester)
    evaluations = query.all()
    return evaluations


@router.get("/my/evaluations", response_model=List[schemas.EvaluationResponse])
def read_my_evaluations(
    semester: str = None,
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")

    query = db.query(models.Evaluation).options(
        joinedload(models.Evaluation.student).joinedload(models.Student.user)
    ).filter(models.Evaluation.student_id == student.id)
    if semester:
        query = query.filter(models.Evaluation.semester == semester)
    evaluations = query.all()
    return evaluations


@router.get("/my/student-evaluations", response_model=List[schemas.EvaluationResponse])
def read_my_student_evaluations(
    semester: str = None,
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    teacher = db.query(models.Teacher).filter(models.Teacher.user_id == current_user.id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="导师信息不存在")

    query = db.query(models.Evaluation).options(
        joinedload(models.Evaluation.student).joinedload(models.Student.user)
    ).filter(models.Evaluation.teacher_id == teacher.id)
    if semester:
        query = query.filter(models.Evaluation.semester == semester)
    evaluations = query.all()
    return evaluations


@router.get("/{evaluation_id}", response_model=schemas.EvaluationResponse)
def read_evaluation(evaluation_id: int, db: Session = Depends(get_db)):
    evaluation = db.query(models.Evaluation).options(
        joinedload(models.Evaluation.student).joinedload(models.Student.user)
    ).filter(models.Evaluation.id == evaluation_id).first()
    if evaluation is None:
        raise HTTPException(status_code=404, detail="评价不存在")
    return evaluation


@router.put("/{evaluation_id}", response_model=schemas.EvaluationResponse)
def update_evaluation(
    evaluation_id: int,
    evaluation_update: schemas.EvaluationCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.TEACHER, models.UserRole.ADMIN))
):
    evaluation = db.query(models.Evaluation).filter(models.Evaluation.id == evaluation_id).first()
    if evaluation is None:
        raise HTTPException(status_code=404, detail="评价不存在")

    for key, value in evaluation_update.dict(exclude_unset=True).items():
        setattr(evaluation, key, value)

    db.commit()
    db.refresh(evaluation)
    return evaluation


@router.delete("/{evaluation_id}")
def delete_evaluation(
    evaluation_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN))
):
    evaluation = db.query(models.Evaluation).filter(models.Evaluation.id == evaluation_id).first()
    if evaluation is None:
        raise HTTPException(status_code=404, detail="评价不存在")

    db.delete(evaluation)
    db.commit()
    return {"message": "删除成功"}
