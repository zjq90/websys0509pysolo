from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/units", response_model=schemas.JointTrainingUnitResponse)
def create_joint_unit(
    unit: schemas.JointTrainingUnitCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN))
):
    existing_unit = db.query(models.JointTrainingUnit).filter(
        models.JointTrainingUnit.code == unit.code
    ).first()
    if existing_unit:
        raise HTTPException(status_code=400, detail="联合培养单位代码已存在")

    db_unit = models.JointTrainingUnit(**unit.dict(), is_active=True)
    db.add(db_unit)
    db.commit()
    db.refresh(db_unit)
    return db_unit


@router.get("/units", response_model=List[schemas.JointTrainingUnitResponse])
def read_joint_units(
    skip: int = 0,
    limit: int = 100,
    is_active: bool = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.JointTrainingUnit)
    if is_active is not None:
        query = query.filter(models.JointTrainingUnit.is_active == is_active)
    units = query.offset(skip).limit(limit).all()
    return units


@router.post("/records", response_model=schemas.JointTrainingRecord)
def create_joint_record(
    record: schemas.JointTrainingRecordCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    student = db.query(models.Student).filter(models.Student.id == record.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    unit = db.query(models.JointTrainingUnit).filter(models.JointTrainingUnit.id == record.unit_id).first()
    if not unit:
        raise HTTPException(status_code=404, detail="联合培养单位不存在")

    db_record = models.JointTrainingRecord(**record.dict(), status="active")
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/records")
def read_joint_records(
    student_id: int = None,
    unit_id: int = None,
    status: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.JointTrainingRecord)
    if student_id:
        query = query.filter(models.JointTrainingRecord.student_id == student_id)
    if unit_id:
        query = query.filter(models.JointTrainingRecord.unit_id == unit_id)
    if status:
        query = query.filter(models.JointTrainingRecord.status == status)
    records = query.all()
    return records


@router.post("/grades/sync")
def sync_joint_grade(
    grade_data: schemas.JointTrainingGradeSync,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.student_no == grade_data.student_no
    ).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    unit = db.query(models.JointTrainingUnit).filter(
        models.JointTrainingUnit.code == grade_data.unit_code
    ).first()
    if not unit:
        raise HTTPException(status_code=404, detail="联合培养单位不存在")

    course = db.query(models.Course).filter(
        models.Course.code == grade_data.course_code
    ).first()
    if not course:
        course = models.Course(
            code=grade_data.course_code,
            name=grade_data.course_name,
            credits=grade_data.credits,
            course_type="elective"
        )
        db.add(course)
        db.commit()
        db.refresh(course)

    existing_grade = db.query(models.Grade).filter(
        models.Grade.student_id == student.id,
        models.Grade.course_id == course.id,
        models.Grade.semester == grade_data.semester
    ).first()

    if existing_grade:
        existing_grade.score = grade_data.score
        existing_grade.is_from_joint_unit = True
        existing_grade.joint_unit_name = unit.name
    else:
        db_grade = models.Grade(
            student_id=student.id,
            course_id=course.id,
            semester=grade_data.semester,
            score=grade_data.score,
            status=models.GradeStatus.CONFIRMED,
            is_from_joint_unit=True,
            joint_unit_name=unit.name
        )
        db.add(db_grade)

    db.commit()
    return {"message": "成绩同步成功", "student": student.user.real_name, "course": course.name}


@router.get("/my/joint-records")
def read_my_joint_records(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")

    records = db.query(models.JointTrainingRecord).filter(
        models.JointTrainingRecord.student_id == student.id
    ).all()
    return records
