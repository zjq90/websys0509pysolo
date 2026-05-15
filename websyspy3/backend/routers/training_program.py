from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
from security import require_role

router = APIRouter()


@router.post("/", response_model=schemas.TrainingProgramResponse)
def create_training_program(
    training_program: schemas.TrainingProgramCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    db_program = models.TrainingProgram(**training_program.dict())
    db.add(db_program)
    db.commit()
    db.refresh(db_program)
    return db_program


@router.get("/", response_model=List[schemas.TrainingProgramResponse])
def read_training_programs(
    skip: int = 0,
    limit: int = 100,
    department_id: int = None,
    major: str = None,
    grade: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.TrainingProgram)
    if department_id:
        query = query.filter(models.TrainingProgram.department_id == department_id)
    if major:
        query = query.filter(models.TrainingProgram.major == major)
    if grade:
        query = query.filter(models.TrainingProgram.grade == grade)
    programs = query.offset(skip).limit(limit).all()
    return programs


@router.get("/{program_id}", response_model=schemas.TrainingProgramResponse)
def read_training_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(models.TrainingProgram).filter(models.TrainingProgram.id == program_id).first()
    if program is None:
        raise HTTPException(status_code=404, detail="培养方案不存在")
    return program


@router.post("/{program_id}/courses")
def add_course_to_program(
    program_id: int,
    course_data: schemas.TrainingProgramCourseCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    program = db.query(models.TrainingProgram).filter(models.TrainingProgram.id == program_id).first()
    if program is None:
        raise HTTPException(status_code=404, detail="培养方案不存在")

    course = db.query(models.Course).filter(models.Course.id == course_data.course_id).first()
    if course is None:
        raise HTTPException(status_code=404, detail="课程不存在")

    existing = db.query(models.TrainingProgramCourse).filter(
        models.TrainingProgramCourse.training_program_id == program_id,
        models.TrainingProgramCourse.course_id == course_data.course_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="课程已在培养方案中")

    db_course = models.TrainingProgramCourse(
        training_program_id=program_id,
        **course_data.dict()
    )
    db.add(db_course)
    db.commit()
    return {"message": "添加成功"}


@router.get("/{program_id}/courses")
def get_program_courses(program_id: int, db: Session = Depends(get_db)):
    program = db.query(models.TrainingProgram).filter(models.TrainingProgram.id == program_id).first()
    if program is None:
        raise HTTPException(status_code=404, detail="培养方案不存在")

    courses = db.query(models.TrainingProgramCourse).filter(
        models.TrainingProgramCourse.training_program_id == program_id
    ).all()
    return courses


@router.put("/{program_id}", response_model=schemas.TrainingProgramResponse)
def update_training_program(
    program_id: int,
    program_update: schemas.TrainingProgramUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    program = db.query(models.TrainingProgram).filter(models.TrainingProgram.id == program_id).first()
    if program is None:
        raise HTTPException(status_code=404, detail="培养方案不存在")

    for key, value in program_update.dict(exclude_unset=True).items():
        setattr(program, key, value)

    db.commit()
    db.refresh(program)
    return program


@router.delete("/{program_id}")
def delete_training_program(
    program_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN))
):
    program = db.query(models.TrainingProgram).filter(models.TrainingProgram.id == program_id).first()
    if program is None:
        raise HTTPException(status_code=404, detail="培养方案不存在")

    db.delete(program)
    db.commit()
    return {"message": "删除成功"}
