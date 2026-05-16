from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from ..database.database import get_db
from ..database.models import User, Student, LeaveApplication
from ..schemas.leave_schemas import (
    LeaveApplicationCreate, LeaveApplicationReview, LeaveApplicationResponse,
    LeaveStats
)
from ..core.security import get_current_active_user, require_role

router = APIRouter(prefix="/api/leave", tags=["请假管理"])


@router.post("/applications", response_model=LeaveApplicationResponse)
def create_leave_application(
    application: LeaveApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    if application.end_date < application.start_date:
        raise HTTPException(status_code=400, detail="结束日期不能早于开始日期")
    
    db_application = LeaveApplication(
        student_id=student.id,
        **application.dict()
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/applications", response_model=List[LeaveApplicationResponse])
def get_leave_applications(
    status: str = None,
    leave_type: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        query = db.query(LeaveApplication).filter(LeaveApplication.student_id == student.id)
    else:
        query = db.query(LeaveApplication)
    
    if status:
        query = query.filter(LeaveApplication.status == status)
    if leave_type:
        query = query.filter(LeaveApplication.leave_type == leave_type)
    
    return query.order_by(LeaveApplication.application_date.desc()).all()


@router.get("/applications/{app_id}", response_model=LeaveApplicationResponse)
def get_leave_application(
    app_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_app = db.query(LeaveApplication).filter(LeaveApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if db_app.student_id != student.id:
            raise HTTPException(status_code=403, detail="无权查看")
    
    return db_app


@router.put("/applications/{app_id}/review", response_model=LeaveApplicationResponse)
def review_leave_application(
    app_id: int,
    review: LeaveApplicationReview,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(LeaveApplication).filter(LeaveApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    db_app.status = review.status
    db_app.review_comment = review.review_comment
    db_app.review_date = datetime.now()
    db_app.reviewer_id = current_user.id
    
    db.commit()
    db.refresh(db_app)
    return db_app


@router.put("/applications/{app_id}/cancel")
def cancel_leave_application(
    app_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    db_app = db.query(LeaveApplication).filter(
        LeaveApplication.id == app_id,
        LeaveApplication.student_id == student.id
    ).first()
    
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if db_app.is_cancelled:
        raise HTTPException(status_code=400, detail="该请假已销假")
    
    db_app.is_cancelled = True
    db_app.cancel_date = datetime.now()
    
    db.commit()
    return {"message": "销假成功"}


@router.get("/stats", response_model=LeaveStats)
def get_leave_stats(
    student_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(LeaveApplication)
    
    if current_user.role == "student" or student_id:
        if current_user.role == "student":
            student = db.query(Student).filter(Student.user_id == current_user.id).first()
            query = query.filter(LeaveApplication.student_id == student.id)
        else:
            query = query.filter(LeaveApplication.student_id == student_id)
    
    applications = query.all()
    
    total_applications = len(applications)
    pending_count = sum(1 for a in applications if a.status == "待审核")
    approved_count = sum(1 for a in applications if a.status == "已通过")
    rejected_count = sum(1 for a in applications if a.status == "已拒绝")
    total_days = sum(a.days for a in applications if a.status == "已通过")
    
    return {
        "total_applications": total_applications,
        "pending_count": pending_count,
        "approved_count": approved_count,
        "rejected_count": rejected_count,
        "total_days": total_days
    }
