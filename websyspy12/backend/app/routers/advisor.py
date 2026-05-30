from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime

from ..database import get_db
from .. import models, schemas
from ..utils.security import get_current_advisor

router = APIRouter(prefix="/api/advisor", tags=["导师端"])


@router.get("/profile", response_model=schemas.AdvisorProfileResponse)
def get_profile(
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == current_user.id).first()
    if not profile:
        profile = models.AdvisorProfile(user_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
    return profile


@router.put("/profile", response_model=schemas.AdvisorProfileResponse)
def update_profile(
    profile_data: schemas.AdvisorProfileUpdate,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == current_user.id).first()
    if not profile:
        profile = models.AdvisorProfile(user_id=current_user.id)
        db.add(profile)
    
    for key, value in profile_data.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)
    profile.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/advisor-qualifications", response_model=List[schemas.AdvisorQualificationResponse])
def get_my_qualifications(
    type: Optional[str] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    query = db.query(models.AdvisorQualification).filter(models.AdvisorQualification.applicant_id == current_user.id)
    
    if type and type != "all":
        query = query.filter(models.AdvisorQualification.type == type)
    if status and status != "all":
        query = query.filter(models.AdvisorQualification.status == status)
    if year:
        query = query.filter(models.AdvisorQualification.year == year)
    
    results = query.order_by(models.AdvisorQualification.created_at.desc()).all()
    for item in results:
        item.applicant_name = current_user.real_name
    return results


@router.post("/advisor-qualifications", response_model=schemas.AdvisorQualificationResponse)
def create_qualification(
    qual_data: schemas.AdvisorQualificationCreate,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    active_setting = db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.is_active == True).first()
    if active_setting:
        now = datetime.utcnow()
        if not (active_setting.advisor_application_start <= now <= active_setting.advisor_application_end):
            raise HTTPException(status_code=400, detail="当前不在导师申请时间段内")
    
    qualification = models.AdvisorQualification(
        **qual_data.model_dump(),
        applicant_id=current_user.id
    )
    db.add(qualification)
    db.commit()
    db.refresh(qualification)
    qualification.applicant_name = current_user.real_name
    return qualification


@router.put("/advisor-qualifications/{qualification_id}", response_model=schemas.AdvisorQualificationResponse)
def update_qualification(
    qualification_id: int,
    qual_data: schemas.AdvisorQualificationUpdate,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    qualification = db.query(models.AdvisorQualification).filter(
        models.AdvisorQualification.id == qualification_id,
        models.AdvisorQualification.applicant_id == current_user.id
    ).first()
    if not qualification:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if qualification.status != "pending":
        raise HTTPException(status_code=400, detail="只能修改待审批的申请")
    
    for key, value in qual_data.model_dump(exclude_unset=True).items():
        setattr(qualification, key, value)
    qualification.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(qualification)
    qualification.applicant_name = current_user.real_name
    return qualification


@router.delete("/advisor-qualifications/{qualification_id}")
def delete_qualification(
    qualification_id: int,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    qualification = db.query(models.AdvisorQualification).filter(
        models.AdvisorQualification.id == qualification_id,
        models.AdvisorQualification.applicant_id == current_user.id
    ).first()
    if not qualification:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if qualification.status != "pending":
        raise HTTPException(status_code=400, detail="只能删除待审批的申请")
    
    db.delete(qualification)
    db.commit()
    return {"message": "删除成功"}


@router.get("/recruitment-applications", response_model=List[schemas.RecruitmentApplicationResponse])
def get_my_recruitment_applications(
    type: Optional[str] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    query = db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.advisor_id == current_user.id)
    
    if type and type != "all":
        query = query.filter(models.RecruitmentApplication.type == type)
    if status and status != "all":
        query = query.filter(models.RecruitmentApplication.status == status)
    if year:
        query = query.filter(models.RecruitmentApplication.year == year)
    
    results = query.order_by(models.RecruitmentApplication.created_at.desc()).all()
    for item in results:
        item.advisor_name = current_user.real_name
    return results


@router.post("/recruitment-applications", response_model=schemas.RecruitmentApplicationResponse)
def create_recruitment_application(
    app_data: schemas.RecruitmentApplicationCreate,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    active_setting = db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.is_active == True).first()
    if active_setting:
        now = datetime.utcnow()
        if not (active_setting.advisor_application_start <= now <= active_setting.advisor_application_end):
            raise HTTPException(status_code=400, detail="当前不在导师申请时间段内")
    
    if app_data.qualification_id:
        qualification = db.query(models.AdvisorQualification).filter(
            models.AdvisorQualification.id == app_data.qualification_id,
            models.AdvisorQualification.applicant_id == current_user.id,
            models.AdvisorQualification.status == "approved"
        ).first()
        if not qualification:
            raise HTTPException(status_code=400, detail="请先通过导师资格申请")
    
    application = models.RecruitmentApplication(
        **app_data.model_dump(),
        advisor_id=current_user.id
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    application.advisor_name = current_user.real_name
    return application


@router.put("/recruitment-applications/{app_id}", response_model=schemas.RecruitmentApplicationResponse)
def update_recruitment_application(
    app_id: int,
    app_data: schemas.RecruitmentApplicationUpdate,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    application = db.query(models.RecruitmentApplication).filter(
        models.RecruitmentApplication.id == app_id,
        models.RecruitmentApplication.advisor_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if application.status != "pending":
        raise HTTPException(status_code=400, detail="只能修改待审批的申请")
    
    for key, value in app_data.model_dump(exclude_unset=True).items():
        setattr(application, key, value)
    application.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(application)
    application.advisor_name = current_user.real_name
    return application


@router.delete("/recruitment-applications/{app_id}")
def delete_recruitment_application(
    app_id: int,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    application = db.query(models.RecruitmentApplication).filter(
        models.RecruitmentApplication.id == app_id,
        models.RecruitmentApplication.advisor_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    if application.status != "pending":
        raise HTTPException(status_code=400, detail="只能删除待审批的申请")
    
    db.delete(application)
    db.commit()
    return {"message": "删除成功"}


@router.get("/my-applicants", response_model=List[schemas.ApplicationResponse])
def get_my_applicants(
    status: Optional[str] = None,
    year: Optional[int] = None,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    query = db.query(models.Application).filter(models.Application.advisor_id == current_user.id)
    
    if status and status != "all":
        query = query.filter(models.Application.status == status)
    if year:
        query = query.filter(models.Application.year == year)
    
    results = query.order_by(models.Application.created_at.desc()).all()
    
    for item in results:
        item.student_name = item.student.real_name
        item.advisor_name = current_user.real_name
        if item.plan:
            item.plan_name = item.plan.name
    
    return results


@router.put("/my-applicants/{app_id}/approve")
def approve_interview(
    app_id: int,
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.advisor_id == current_user.id
    ).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    application.current_stage = "学院管理员审核"
    application.status = "final_review"
    application.updated_at = datetime.utcnow()
    
    db.add(models.ApprovalRecord(
        application_id=application.id,
        stage="导师面试",
        status="approved",
        comment="导师面试通过",
        approver_id=current_user.id,
        approved_at=datetime.utcnow()
    ))
    
    db.commit()
    db.refresh(application)
    
    application.student_name = application.student.real_name
    application.advisor_name = current_user.real_name
    if application.plan:
        application.plan_name = application.plan.name
    
    return application


@router.get("/recruitment-settings/active")
def get_active_recruitment_setting(
    current_user: models.User = Depends(get_current_advisor),
    db: Session = Depends(get_db)
):
    setting = db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.is_active == True).first()
    return setting
