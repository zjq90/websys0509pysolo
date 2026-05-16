from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from ..database.database import get_db
from ..database.models import User, Student, AssistantPosition, AssistantApplication, Admin
from ..schemas.assistant_schemas import (
    AssistantPositionCreate, AssistantPositionUpdate, AssistantPositionResponse,
    AssistantApplicationCreate, AssistantApplicationReview, AssistantApplicationResponse,
    SalaryPayment
)
from ..core.security import get_current_active_user, require_role

router = APIRouter(prefix="/api/assistant", tags=["助理管理"])


@router.post("/positions", response_model=AssistantPositionResponse)
def create_position(
    position: AssistantPositionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    admin = db.query(Admin).filter(Admin.user_id == current_user.id).first()
    db_position = AssistantPosition(
        **position.dict(),
        creator_id=admin.id if admin else None
    )
    db.add(db_position)
    db.commit()
    db.refresh(db_position)
    return db_position


@router.get("/positions", response_model=List[AssistantPositionResponse])
def get_positions(
    position_type: str = None,
    is_active: bool = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(AssistantPosition)
    if position_type:
        query = query.filter(AssistantPosition.position_type == position_type)
    if is_active is not None:
        query = query.filter(AssistantPosition.is_active == is_active)
    return query.all()


@router.get("/positions/{position_id}", response_model=AssistantPositionResponse)
def get_position(
    position_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    position = db.query(AssistantPosition).filter(AssistantPosition.id == position_id).first()
    if not position:
        raise HTTPException(status_code=404, detail="岗位不存在")
    return position


@router.put("/positions/{position_id}", response_model=AssistantPositionResponse)
def update_position(
    position_id: int,
    position: AssistantPositionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_position = db.query(AssistantPosition).filter(AssistantPosition.id == position_id).first()
    if not db_position:
        raise HTTPException(status_code=404, detail="岗位不存在")
    
    for key, value in position.dict(exclude_unset=True).items():
        setattr(db_position, key, value)
    
    db.commit()
    db.refresh(db_position)
    return db_position


@router.post("/applications", response_model=AssistantApplicationResponse)
def create_application(
    application: AssistantApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    position = db.query(AssistantPosition).filter(AssistantPosition.id == application.position_id).first()
    if not position or not position.is_active:
        raise HTTPException(status_code=400, detail="岗位不存在或已关闭")
    
    existing = db.query(AssistantApplication).filter(
        AssistantApplication.student_id == student.id,
        AssistantApplication.position_id == application.position_id,
        AssistantApplication.status.in_(["待审核", "已通过"])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="已申请过该岗位")
    
    applicant_count = db.query(AssistantApplication).filter(
        AssistantApplication.position_id == application.position_id,
        AssistantApplication.status == "已通过"
    ).count()
    if applicant_count >= position.max_applicants:
        raise HTTPException(status_code=400, detail="该岗位已招满")
    
    db_application = AssistantApplication(
        student_id=student.id,
        **application.dict()
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/applications", response_model=List[AssistantApplicationResponse])
def get_applications(
    status: str = None,
    position_type: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        query = db.query(AssistantApplication).filter(AssistantApplication.student_id == student.id)
    else:
        query = db.query(AssistantApplication)
    
    if status:
        query = query.filter(AssistantApplication.status == status)
    
    if position_type:
        query = query.join(AssistantPosition).filter(AssistantPosition.position_type == position_type)
    
    return query.all()


@router.put("/applications/{app_id}/review", response_model=AssistantApplicationResponse)
def review_application(
    app_id: int,
    review: AssistantApplicationReview,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(AssistantApplication).filter(AssistantApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    db_app.status = review.status
    db_app.review_comment = review.review_comment
    db_app.review_date = datetime.now()
    db_app.reviewer_id = current_user.id
    
    db.commit()
    db.refresh(db_app)
    return db_app


@router.post("/salary/pay")
def pay_salary(
    payment: SalaryPayment,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(AssistantApplication).filter(
        AssistantApplication.id == payment.application_id,
        AssistantApplication.status == "已通过"
    ).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在或未通过")
    
    if db_app.salary_paid:
        raise HTTPException(status_code=400, detail="该酬金已发放")
    
    db_app.salary_paid = True
    db_app.salary_date = payment.payment_date
    
    db.commit()
    return {"message": "酬金发放成功"}
