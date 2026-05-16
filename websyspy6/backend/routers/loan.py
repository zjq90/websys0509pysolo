from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from io import StringIO
import csv

from ..database.database import get_db
from ..database.models import User, Student, LoanConfig, LoanApplication, Admin
from ..schemas.loan_schemas import (
    LoanConfigCreate, LoanConfigUpdate, LoanConfigResponse,
    LoanApplicationCreate, LoanApplicationReview, LoanApplicationResponse,
    LoanStats
)
from ..core.security import get_current_active_user, require_role
from fastapi.responses import StreamingResponse

router = APIRouter(prefix="/api/loan", tags=["助学贷款管理"])


@router.post("/configs", response_model=LoanConfigResponse)
def create_loan_config(
    config: LoanConfigCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    admin = db.query(Admin).filter(Admin.user_id == current_user.id).first()
    db_config = LoanConfig(
        **config.dict(),
        creator_id=admin.id if admin else None
    )
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config


@router.get("/configs", response_model=List[LoanConfigResponse])
def get_loan_configs(
    is_active: bool = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(LoanConfig)
    if is_active is not None:
        query = query.filter(LoanConfig.is_active == is_active)
    return query.all()


@router.put("/configs/{config_id}", response_model=LoanConfigResponse)
def update_loan_config(
    config_id: int,
    config: LoanConfigUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_config = db.query(LoanConfig).filter(LoanConfig.id == config_id).first()
    if not db_config:
        raise HTTPException(status_code=404, detail="配置不存在")
    
    for key, value in config.dict(exclude_unset=True).items():
        setattr(db_config, key, value)
    
    db.commit()
    db.refresh(db_config)
    return db_config


@router.post("/applications", response_model=LoanApplicationResponse)
def create_loan_application(
    application: LoanApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    config = db.query(LoanConfig).filter(
        LoanConfig.id == application.config_id,
        LoanConfig.is_active == True
    ).first()
    if not config:
        raise HTTPException(status_code=400, detail="配置不存在或已关闭")
    
    today = datetime.now().date()
    if today < config.application_start or today > config.application_end:
        raise HTTPException(status_code=400, detail="不在申请时间范围内")
    
    if application.amount > config.max_amount:
        raise HTTPException(status_code=400, detail=f"申请金额不能超过{config.max_amount}元")
    
    existing = db.query(LoanApplication).filter(
        LoanApplication.student_id == student.id,
        LoanApplication.config_id == application.config_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="已申请过该年度助学贷款")
    
    db_application = LoanApplication(
        student_id=student.id,
        **application.dict()
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/applications", response_model=List[LoanApplicationResponse])
def get_loan_applications(
    status: str = None,
    config_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        query = db.query(LoanApplication).filter(LoanApplication.student_id == student.id)
    else:
        query = db.query(LoanApplication)
    
    if status:
        query = query.filter(LoanApplication.status == status)
    if config_id:
        query = query.filter(LoanApplication.config_id == config_id)
    
    return query.all()


@router.put("/applications/{app_id}/review", response_model=LoanApplicationResponse)
def review_loan_application(
    app_id: int,
    review: LoanApplicationReview,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(LoanApplication).filter(LoanApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    db_app.status = review.status
    db_app.review_comment = review.review_comment
    db_app.review_date = datetime.now()
    db_app.reviewer_id = current_user.id
    
    db.commit()
    db.refresh(db_app)
    return db_app


@router.get("/stats", response_model=LoanStats)
def get_loan_stats(
    config_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    query = db.query(LoanApplication)
    if config_id:
        query = query.filter(LoanApplication.config_id == config_id)
    
    applications = query.all()
    
    total_applications = len(applications)
    pending_count = sum(1 for a in applications if a.status == "待审核")
    approved_count = sum(1 for a in applications if a.status == "已通过")
    rejected_count = sum(1 for a in applications if a.status == "已拒绝")
    total_amount = sum(a.amount for a in applications)
    approved_amount = sum(a.amount for a in applications if a.status == "已通过")
    
    return {
        "total_applications": total_applications,
        "pending_count": pending_count,
        "approved_count": approved_count,
        "rejected_count": rejected_count,
        "total_amount": total_amount,
        "approved_amount": approved_amount
    }


@router.get("/export")
def export_loan_applications(
    config_id: int = None,
    status: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    query = db.query(LoanApplication).join(Student)
    if config_id:
        query = query.filter(LoanApplication.config_id == config_id)
    if status:
        query = query.filter(LoanApplication.status == status)
    
    applications = query.all()
    
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "学号", "姓名", "学院", "专业", "申请金额", "家庭年收入",
        "家庭成员数", "申请时间", "状态", "审核意见", "审核时间"
    ])
    
    for app in applications:
        writer.writerow([
            app.student.student_id,
            app.student.name,
            app.student.department,
            app.student.major,
            app.amount,
            app.family_income,
            app.family_members,
            app.application_date.strftime("%Y-%m-%d %H:%M:%S"),
            app.status,
            app.review_comment or "",
            app.review_date.strftime("%Y-%m-%d %H:%M:%S") if app.review_date else ""
        ])
    
    output.seek(0)
    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=loan_applications.csv"}
    )
