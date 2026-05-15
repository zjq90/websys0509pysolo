from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from datetime import datetime

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/", response_model=schemas.PersonalPlanResponse)
def create_personal_plan(
    plan: schemas.PersonalPlanCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    existing_plan = db.query(models.PersonalPlan).filter(
        models.PersonalPlan.student_id == plan.student_id
    ).first()
    if existing_plan:
        raise HTTPException(status_code=400, detail="学生已有个人培养计划")

    db_plan = models.PersonalPlan(**plan.dict(), status="draft")
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan


@router.get("/", response_model=List[schemas.PersonalPlanResponse])
def read_personal_plans(
    skip: int = 0,
    limit: int = 100,
    student_id: int = None,
    status: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.PersonalPlan).options(
        joinedload(models.PersonalPlan.student).joinedload(models.Student.user),
        joinedload(models.PersonalPlan.training_program)
    )
    if student_id:
        query = query.filter(models.PersonalPlan.student_id == student_id)
    if status:
        query = query.filter(models.PersonalPlan.status == status)
    plans = query.offset(skip).limit(limit).all()
    return plans


@router.get("/my/plan", response_model=schemas.PersonalPlanResponse)
def read_my_plan(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")

    plan = db.query(models.PersonalPlan).options(
        joinedload(models.PersonalPlan.student).joinedload(models.Student.user),
        joinedload(models.PersonalPlan.training_program)
    ).filter(models.PersonalPlan.student_id == student.id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")
    return plan


@router.get("/{plan_id}", response_model=schemas.PersonalPlanResponse)
def read_personal_plan(plan_id: int, db: Session = Depends(get_db)):
    plan = db.query(models.PersonalPlan).options(
        joinedload(models.PersonalPlan.student).joinedload(models.Student.user),
        joinedload(models.PersonalPlan.training_program)
    ).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")
    return plan


@router.post("/{plan_id}/courses")
def add_course_to_plan(
    plan_id: int,
    course_data: schemas.PersonalPlanCourseCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    plan = db.query(models.PersonalPlan).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")

    if plan.status != "draft":
        raise HTTPException(status_code=400, detail="计划已提交，无法修改")

    course = db.query(models.Course).filter(models.Course.id == course_data.course_id).first()
    if course is None:
        raise HTTPException(status_code=404, detail="课程不存在")

    existing = db.query(models.PersonalPlanCourse).filter(
        models.PersonalPlanCourse.personal_plan_id == plan_id,
        models.PersonalPlanCourse.course_id == course_data.course_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="课程已在培养计划中")

    db_course = models.PersonalPlanCourse(
        personal_plan_id=plan_id,
        **course_data.dict()
    )
    db.add(db_course)
    db.commit()
    return {"message": "添加成功"}


@router.get("/{plan_id}/courses", response_model=List[schemas.PersonalPlanCourseResponse])
def get_plan_courses(plan_id: int, db: Session = Depends(get_db)):
    plan = db.query(models.PersonalPlan).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")

    courses = db.query(models.PersonalPlanCourse).options(
        joinedload(models.PersonalPlanCourse.course)
    ).filter(
        models.PersonalPlanCourse.personal_plan_id == plan_id
    ).all()
    return courses


@router.post("/{plan_id}/submit")
def submit_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    plan = db.query(models.PersonalPlan).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")

    plan.status = "submitted"
    plan.submitted_at = datetime.utcnow()
    db.commit()
    return {"message": "提交成功"}


@router.post("/{plan_id}/approve")
def approve_plan(
    plan_id: int,
    comment: str = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.TEACHER, models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    plan = db.query(models.PersonalPlan).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")

    plan.status = "approved"
    plan.approved_at = datetime.utcnow()
    plan.supervisor_comment = comment
    db.commit()
    return {"message": "审核通过"}


@router.put("/{plan_id}", response_model=schemas.PersonalPlanResponse)
def update_personal_plan(
    plan_id: int,
    plan_update: schemas.PersonalPlanUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.TEACHER, models.UserRole.ADMIN))
):
    plan = db.query(models.PersonalPlan).filter(models.PersonalPlan.id == plan_id).first()
    if plan is None:
        raise HTTPException(status_code=404, detail="个人培养计划不存在")

    for key, value in plan_update.dict(exclude_unset=True).items():
        setattr(plan, key, value)

    db.commit()
    db.refresh(plan)
    return plan
