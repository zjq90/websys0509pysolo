from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
import os
import shutil

from ..database import get_db
from .. import models, schemas
from ..utils.security import get_current_student

router = APIRouter(prefix="/api/student", tags=["学生端"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.get("/profile", response_model=schemas.StudentProfileResponse)
def get_profile(
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    profile = db.query(models.StudentProfile).filter(models.StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = models.StudentProfile(user_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
    return profile


@router.put("/profile", response_model=schemas.StudentProfileResponse)
def update_profile(
    profile_data: schemas.StudentProfileUpdate,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    profile = db.query(models.StudentProfile).filter(models.StudentProfile.user_id == current_user.id).first()
    if not profile:
        profile = models.StudentProfile(user_id=current_user.id)
        db.add(profile)
    
    for key, value in profile_data.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)
    profile.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/applications", response_model=List[schemas.ApplicationResponse])
def get_my_applications(
    plan_id: Optional[int] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    query = db.query(models.Application).filter(models.Application.student_id == current_user.id)
    
    if plan_id:
        query = query.filter(models.Application.plan_id == plan_id)
    if status and status != "all":
        query = query.filter(models.Application.status == status)
    if year:
        query = query.filter(models.Application.year == year)
    
    results = query.order_by(models.Application.created_at.desc()).all()
    
    for item in results:
        item.student_name = current_user.real_name
        if item.advisor:
            item.advisor_name = item.advisor.real_name
        if item.plan:
            item.plan_name = item.plan.name
    
    return results


@router.get("/applications/{app_id}", response_model=schemas.ApplicationResponse)
def get_application_detail(
    app_id: int,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.student_id == current_user.id
    ).first()
    
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    application.student_name = current_user.real_name
    if application.advisor:
        application.advisor_name = application.advisor.real_name
    if application.plan:
        application.plan_name = application.plan.name
    
    return application


@router.post("/applications", response_model=schemas.ApplicationResponse)
def create_application(
    app_data: schemas.ApplicationCreate,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    plan = db.query(models.RecruitmentPlan).filter(
        models.RecruitmentPlan.id == app_data.plan_id,
        models.RecruitmentPlan.is_published == True
    ).first()
    if not plan:
        raise HTTPException(status_code=400, detail="招录计划不存在或未发布")
    
    existing = db.query(models.Application).filter(
        models.Application.student_id == current_user.id,
        models.Application.plan_id == app_data.plan_id,
        models.Application.recruitment_id == app_data.recruitment_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="您已申请过该导师的招录计划")
    
    application = models.Application(
        **app_data.model_dump(),
        student_id=current_user.id,
        status="pending",
        current_stage="资料初审"
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    
    application.student_name = current_user.real_name
    if application.advisor:
        application.advisor_name = application.advisor.real_name
    if application.plan:
        application.plan_name = application.plan.name
    
    return application


@router.put("/applications/{app_id}", response_model=schemas.ApplicationResponse)
def update_application(
    app_id: int,
    app_data: schemas.ApplicationUpdate,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.student_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if application.status not in ["pending", "returned"]:
        raise HTTPException(status_code=400, detail="只能修改待审核或已退回的申请")
    
    for key, value in app_data.model_dump(exclude_unset=True).items():
        setattr(application, key, value)
    application.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(application)
    
    application.student_name = current_user.real_name
    if application.advisor:
        application.advisor_name = application.advisor.real_name
    if application.plan:
        application.plan_name = application.plan.name
    
    return application


@router.post("/applications/{app_id}/attachments", response_model=schemas.ApplicationAttachmentResponse)
async def upload_attachment(
    app_id: int,
    category: str,
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.student_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if application.status not in ["pending", "returned"]:
        raise HTTPException(status_code=400, detail="只能修改待审核或已退回的申请")
    
    app_dir = os.path.join(UPLOAD_DIR, f"application_{app_id}")
    os.makedirs(app_dir, exist_ok=True)
    
    file_path = os.path.join(app_dir, f"{datetime.now().timestamp()}_{file.filename}")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    file_size = os.path.getsize(file_path)
    file_type = file.content_type
    
    attachment = models.ApplicationAttachment(
        application_id=app_id,
        file_name=file.filename,
        file_path=file_path,
        file_size=file_size,
        file_type=file_type,
        category=category
    )
    db.add(attachment)
    db.commit()
    db.refresh(attachment)
    
    return attachment


@router.delete("/applications/{app_id}/attachments/{attachment_id}")
def delete_attachment(
    app_id: int,
    attachment_id: int,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.student_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    attachment = db.query(models.ApplicationAttachment).filter(
        models.ApplicationAttachment.id == attachment_id,
        models.ApplicationAttachment.application_id == app_id
    ).first()
    if not attachment:
        raise HTTPException(status_code=404, detail="附件不存在")
    
    if application.status not in ["pending", "returned"]:
        raise HTTPException(status_code=400, detail="只能修改待审核或已退回的申请")
    
    if os.path.exists(attachment.file_path):
        os.remove(attachment.file_path)
    
    db.delete(attachment)
    db.commit()
    return {"message": "删除成功"}


@router.get("/applications/{app_id}/attachments", response_model=List[schemas.ApplicationAttachmentResponse])
def get_attachments(
    app_id: int,
    current_user: models.User = Depends(get_current_student),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.student_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    return application.attachments
