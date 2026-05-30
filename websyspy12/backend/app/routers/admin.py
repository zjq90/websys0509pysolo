from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime

from ..database import get_db
from .. import models, schemas
from ..utils.security import get_current_admin, hash_password
from ..utils.notifications import send_approval_status_notification

router = APIRouter(prefix="/api/admin", tags=["管理员端"])


@router.get("/users", response_model=List[schemas.UserResponse])
def get_users(
    role: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.User)
    if role:
        query = query.filter(models.User.role == role)
    return query.offset(skip).limit(limit).all()


@router.post("/users", response_model=schemas.UserResponse)
def create_user(
    user_data: schemas.UserCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    existing = db.query(models.User).filter(
        (models.User.username == user_data.username) |
        (models.User.employee_id == user_data.employee_id)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名或工号已存在")
    
    user = models.User(
        **user_data.model_dump(exclude={"password"}),
        password_hash=hash_password(user_data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    if user_data.role == "advisor":
        profile = models.AdvisorProfile(user_id=user.id)
        db.add(profile)
    elif user_data.role == "student":
        profile = models.StudentProfile(user_id=user.id)
        db.add(profile)
    db.commit()
    
    return user


@router.put("/users/{user_id}", response_model=schemas.UserResponse)
def update_user(
    user_id: int,
    user_data: schemas.UserUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    for key, value in user_data.model_dump(exclude_unset=True).items():
        setattr(user, key, value)
    user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(user)
    return user


@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    db.delete(user)
    db.commit()
    return {"message": "删除成功"}


@router.get("/recruitment-settings", response_model=List[schemas.RecruitmentSettingResponse])
def get_recruitment_settings(
    year: Optional[int] = None,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.RecruitmentSetting)
    if year:
        query = query.filter(models.RecruitmentSetting.year == year)
    if is_active is not None:
        query = query.filter(models.RecruitmentSetting.is_active == is_active)
    return query.order_by(models.RecruitmentSetting.created_at.desc()).all()


@router.post("/recruitment-settings", response_model=schemas.RecruitmentSettingResponse)
def create_recruitment_setting(
    setting_data: schemas.RecruitmentSettingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    if setting_data.is_active:
        db.query(models.RecruitmentSetting).update({"is_active": False})
    
    setting = models.RecruitmentSetting(**setting_data.model_dump())
    db.add(setting)
    db.commit()
    db.refresh(setting)
    return setting


@router.put("/recruitment-settings/{setting_id}", response_model=schemas.RecruitmentSettingResponse)
def update_recruitment_setting(
    setting_id: int,
    setting_data: schemas.RecruitmentSettingUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    setting = db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.id == setting_id).first()
    if not setting:
        raise HTTPException(status_code=404, detail="设置不存在")
    
    if setting_data.is_active:
        db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.id != setting_id).update({"is_active": False})
    
    for key, value in setting_data.model_dump(exclude_unset=True).items():
        setattr(setting, key, value)
    setting.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(setting)
    return setting


@router.delete("/recruitment-settings/{setting_id}")
def delete_recruitment_setting(
    setting_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    setting = db.query(models.RecruitmentSetting).filter(models.RecruitmentSetting.id == setting_id).first()
    if not setting:
        raise HTTPException(status_code=404, detail="设置不存在")
    db.delete(setting)
    db.commit()
    return {"message": "删除成功"}


@router.get("/advisor-qualifications", response_model=List[schemas.AdvisorQualificationResponse])
def get_advisor_qualifications(
    type: Optional[str] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    employee_id: Optional[str] = None,
    name: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.AdvisorQualification).join(models.User, models.AdvisorQualification.applicant_id == models.User.id)
    
    if type and type != "all":
        query = query.filter(models.AdvisorQualification.type == type)
    if status and status != "all":
        query = query.filter(models.AdvisorQualification.status == status)
    if year:
        query = query.filter(models.AdvisorQualification.year == year)
    if employee_id:
        query = query.filter(models.User.employee_id.like(f"%{employee_id}%"))
    if name:
        query = query.filter(models.User.real_name.like(f"%{name}%"))
    
    results = query.order_by(models.AdvisorQualification.created_at.desc()).offset(skip).limit(limit).all()
    
    for item in results:
        item.applicant_name = item.applicant.real_name
    
    return results


@router.put("/advisor-qualifications/{qualification_id}/approve", response_model=schemas.AdvisorQualificationResponse)
def approve_advisor_qualification(
    qualification_id: int,
    approval_data: schemas.AdvisorQualificationUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    qualification = db.query(models.AdvisorQualification).filter(models.AdvisorQualification.id == qualification_id).first()
    if not qualification:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    qualification.status = approval_data.status
    qualification.reject_reason = approval_data.reject_reason
    qualification.approver_id = current_user.id
    qualification.approved_at = datetime.utcnow()
    qualification.updated_at = datetime.utcnow()
    
    if approval_data.status == "approved":
        profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == qualification.applicant_id).first()
        if profile:
            profile.department = qualification.department
            profile.discipline = qualification.discipline
            profile.research_area = qualification.research_area
            profile.mobile_station = qualification.mobile_station
            profile.workstation = qualification.workstation
            profile.title_level = qualification.title
            profile.qualifications = qualification.qualifications
            profile.is_in_library = True
            profile.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(qualification)
    
    send_approval_status_notification(
        db, qualification.applicant_id, "导师资格", qualification.id,
        approval_data.status, current_user.id, approval_data.reject_reason
    )
    
    qualification.applicant_name = qualification.applicant.real_name
    return qualification


@router.post("/advisor-qualifications/batch-approve")
def batch_approve_advisor_qualifications(
    request: schemas.BatchApprovalRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    for qid in request.ids:
        qualification = db.query(models.AdvisorQualification).filter(models.AdvisorQualification.id == qid).first()
        if qualification:
            qualification.status = request.status
            qualification.reject_reason = request.reject_reason
            qualification.approver_id = current_user.id
            qualification.approved_at = datetime.utcnow()
            qualification.updated_at = datetime.utcnow()
            
            if request.status == "approved":
                profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == qualification.applicant_id).first()
                if profile:
                    profile.department = qualification.department
                    profile.discipline = qualification.discipline
                    profile.research_area = qualification.research_area
                    profile.mobile_station = qualification.mobile_station
                    profile.workstation = qualification.workstation
                    profile.title_level = qualification.title
                    profile.qualifications = qualification.qualifications
                    profile.is_in_library = True
                    profile.updated_at = datetime.utcnow()
            
            send_approval_status_notification(
                db, qualification.applicant_id, "导师资格", qualification.id,
                request.status, current_user.id, request.reject_reason
            )
    
    db.commit()
    return {"message": f"批量审批成功，共处理{len(request.ids)}条记录"}


@router.post("/advisor-qualifications/batch-delete")
def batch_delete_advisor_qualifications(
    request: schemas.BatchOperationRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    for qid in request.ids:
        db.query(models.AdvisorQualification).filter(models.AdvisorQualification.id == qid).delete()
    db.commit()
    return {"message": f"批量删除成功，共删除{len(request.ids)}条记录"}


@router.get("/recruitment-applications", response_model=List[schemas.RecruitmentApplicationResponse])
def get_recruitment_applications(
    type: Optional[str] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    employee_id: Optional[str] = None,
    name: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.RecruitmentApplication).join(models.User, models.RecruitmentApplication.advisor_id == models.User.id)
    
    if type and type != "all":
        query = query.filter(models.RecruitmentApplication.type == type)
    if status and status != "all":
        query = query.filter(models.RecruitmentApplication.status == status)
    if year:
        query = query.filter(models.RecruitmentApplication.year == year)
    if employee_id:
        query = query.filter(models.User.employee_id.like(f"%{employee_id}%"))
    if name:
        query = query.filter(models.User.real_name.like(f"%{name}%"))
    
    results = query.order_by(models.RecruitmentApplication.created_at.desc()).offset(skip).limit(limit).all()
    
    for item in results:
        item.advisor_name = item.advisor.real_name
    
    return results


@router.put("/recruitment-applications/{app_id}/approve", response_model=schemas.RecruitmentApplicationResponse)
def approve_recruitment_application(
    app_id: int,
    approval_data: schemas.RecruitmentApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    application = db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    application.status = "approved"
    application.approver_id = current_user.id
    application.approved_at = datetime.utcnow()
    application.updated_at = datetime.utcnow()
    
    if application.qualification_id:
        qual = db.query(models.AdvisorQualification).filter(models.AdvisorQualification.id == application.qualification_id).first()
        if qual:
            profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == application.advisor_id).first()
            if profile:
                profile.is_in_library = True
    
    db.commit()
    db.refresh(application)
    
    send_approval_status_notification(
        db, application.advisor_id, "博士后招录", application.id,
        "approved", current_user.id, None
    )
    
    application.advisor_name = application.advisor.real_name
    return application


@router.put("/recruitment-applications/{app_id}/return")
def return_recruitment_application(
    app_id: int,
    data: dict,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    application = db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    application.status = "returned"
    application.reject_reason = data.get("reject_reason", "")
    application.approver_id = current_user.id
    application.approved_at = datetime.utcnow()
    application.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(application)
    
    send_approval_status_notification(
        db, application.advisor_id, "博士后招录", application.id,
        "returned", current_user.id, data.get("reject_reason")
    )
    
    application.advisor_name = application.advisor.real_name
    return application


@router.put("/recruitment-applications/{app_id}/reject")
def reject_recruitment_application(
    app_id: int,
    data: dict,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    application = db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    application.status = "rejected"
    application.reject_reason = data.get("reject_reason", "")
    application.approver_id = current_user.id
    application.approved_at = datetime.utcnow()
    application.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(application)
    
    send_approval_status_notification(
        db, application.advisor_id, "博士后招录", application.id,
        "rejected", current_user.id, data.get("reject_reason")
    )
    
    application.advisor_name = application.advisor.real_name
    return application


@router.post("/recruitment-applications/batch-approve")
def batch_approve_recruitment_applications(
    request: schemas.BatchApprovalRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    for aid in request.ids:
        application = db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.id == aid).first()
        if application:
            application.status = request.status
            application.reject_reason = request.reject_reason
            application.approver_id = current_user.id
            application.approved_at = datetime.utcnow()
            application.updated_at = datetime.utcnow()
            
            send_approval_status_notification(
                db, application.advisor_id, "博士后招录", application.id,
                request.status, current_user.id, request.reject_reason
            )
    
    db.commit()
    return {"message": f"批量审批成功，共处理{len(request.ids)}条记录"}


@router.post("/recruitment-applications/batch-delete")
def batch_delete_recruitment_applications(
    request: schemas.BatchOperationRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    for aid in request.ids:
        db.query(models.RecruitmentApplication).filter(models.RecruitmentApplication.id == aid).delete()
    db.commit()
    return {"message": f"批量删除成功，共删除{len(request.ids)}条记录"}


@router.get("/recruitment-plans", response_model=List[schemas.RecruitmentPlanResponse])
def get_recruitment_plans(
    type: Optional[str] = None,
    year: Optional[int] = None,
    is_published: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.RecruitmentPlan)
    if type and type != "all":
        query = query.filter(models.RecruitmentPlan.type == type)
    if year:
        query = query.filter(models.RecruitmentPlan.year == year)
    if is_published is not None:
        query = query.filter(models.RecruitmentPlan.is_published == is_published)
    return query.order_by(models.RecruitmentPlan.created_at.desc()).all()


@router.post("/recruitment-plans", response_model=schemas.RecruitmentPlanResponse)
def create_recruitment_plan(
    plan_data: schemas.RecruitmentPlanCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    plan = models.RecruitmentPlan(
        **plan_data.model_dump(exclude={"advisor_ids"}),
        created_by=current_user.id
    )
    db.add(plan)
    db.flush()
    
    if plan_data.advisor_ids:
        for advisor_id in plan_data.advisor_ids:
            recruitment = db.query(models.RecruitmentApplication).filter(
                models.RecruitmentApplication.id == advisor_id,
                models.RecruitmentApplication.status == "approved"
            ).first()
            if recruitment:
                plan_advisor = models.PlanAdvisor(
                    plan_id=plan.id,
                    recruitment_id=recruitment.id,
                    planned_quota=recruitment.planned_quota
                )
                db.add(plan_advisor)
    
    db.commit()
    db.refresh(plan)
    return plan


@router.put("/recruitment-plans/{plan_id}", response_model=schemas.RecruitmentPlanResponse)
def update_recruitment_plan(
    plan_id: int,
    plan_data: schemas.RecruitmentPlanUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    plan = db.query(models.RecruitmentPlan).filter(models.RecruitmentPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    
    if plan.is_published:
        raise HTTPException(status_code=400, detail="已发布的计划不能修改")
    
    for key, value in plan_data.model_dump(exclude_unset=True, exclude={"advisor_ids"}).items():
        setattr(plan, key, value)
    plan.updated_at = datetime.utcnow()
    
    if plan_data.is_published:
        plan.published_at = datetime.utcnow()
    
    if plan_data.advisor_ids is not None:
        db.query(models.PlanAdvisor).filter(models.PlanAdvisor.plan_id == plan_id).delete()
        for advisor_id in plan_data.advisor_ids:
            recruitment = db.query(models.RecruitmentApplication).filter(
                models.RecruitmentApplication.id == advisor_id,
                models.RecruitmentApplication.status == "approved"
            ).first()
            if recruitment:
                plan_advisor = models.PlanAdvisor(
                    plan_id=plan.id,
                    recruitment_id=recruitment.id,
                    planned_quota=recruitment.planned_quota
                )
                db.add(plan_advisor)
    
    db.commit()
    db.refresh(plan)
    return plan


@router.post("/recruitment-plans/{plan_id}/copy", response_model=schemas.RecruitmentPlanResponse)
def copy_recruitment_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    plan = db.query(models.RecruitmentPlan).filter(models.RecruitmentPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    
    new_plan = models.RecruitmentPlan(
        name=f"{plan.name} - 副本",
        type=plan.type,
        year=plan.year,
        start_date=plan.start_date,
        end_date=plan.end_date,
        description=plan.description,
        created_by=current_user.id
    )
    db.add(new_plan)
    db.flush()
    
    for pa in plan.plan_advisors:
        new_pa = models.PlanAdvisor(
            plan_id=new_plan.id,
            recruitment_id=pa.recruitment_id,
            planned_quota=pa.planned_quota
        )
        db.add(new_pa)
    
    db.commit()
    db.refresh(new_plan)
    return new_plan


@router.delete("/recruitment-plans/{plan_id}")
def delete_recruitment_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    plan = db.query(models.RecruitmentPlan).filter(models.RecruitmentPlan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="计划不存在")
    if plan.is_published:
        raise HTTPException(status_code=400, detail="已发布的计划不能删除")
    db.delete(plan)
    db.commit()
    return {"message": "删除成功"}


@router.get("/advisor-library", response_model=List[schemas.AdvisorProfileResponse])
def get_advisor_library(
    department: Optional[str] = None,
    discipline: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.is_in_library == True)
    if department:
        query = query.filter(models.AdvisorProfile.department.like(f"%{department}%"))
    if discipline:
        query = query.filter(models.AdvisorProfile.discipline.like(f"%{discipline}%"))
    return query.all()


@router.put("/advisor-library/{profile_id}/status")
def update_advisor_recruitment_status(
    profile_id: int,
    status: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.id == profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="导师信息不存在")
    
    profile.recruitment_status = status
    profile.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(profile)
    return {"message": "状态更新成功", "status": status}


@router.delete("/advisor-library/{profile_id}")
def delete_advisor_from_library(
    profile_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.id == profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="导师信息不存在")
    
    profile.is_in_library = False
    profile.updated_at = datetime.utcnow()
    db.commit()
    return {"message": "已从导师库中移除"}


@router.get("/approval-processes", response_model=List[schemas.ApprovalProcessResponse])
def get_approval_processes(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    return db.query(models.ApprovalProcess).all()


@router.post("/approval-processes", response_model=schemas.ApprovalProcessResponse)
def create_approval_process(
    process_data: schemas.ApprovalProcessCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    if process_data.is_active:
        db.query(models.ApprovalProcess).update({"is_active": False})
    
    process = models.ApprovalProcess(**process_data.model_dump())
    db.add(process)
    db.commit()
    db.refresh(process)
    return process


@router.put("/approval-processes/{process_id}", response_model=schemas.ApprovalProcessResponse)
def update_approval_process(
    process_id: int,
    process_data: schemas.ApprovalProcessUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    process = db.query(models.ApprovalProcess).filter(models.ApprovalProcess.id == process_id).first()
    if not process:
        raise HTTPException(status_code=404, detail="流程不存在")
    
    if process_data.is_active:
        db.query(models.ApprovalProcess).filter(models.ApprovalProcess.id != process_id).update({"is_active": False})
    
    for key, value in process_data.model_dump(exclude_unset=True).items():
        setattr(process, key, value)
    process.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(process)
    return process


@router.delete("/approval-processes/{process_id}")
def delete_approval_process(
    process_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    process = db.query(models.ApprovalProcess).filter(models.ApprovalProcess.id == process_id).first()
    if not process:
        raise HTTPException(status_code=404, detail="流程不存在")
    db.delete(process)
    db.commit()
    return {"message": "删除成功"}


@router.get("/applications", response_model=List[schemas.ApplicationResponse])
def get_applications(
    plan_id: Optional[int] = None,
    status: Optional[str] = None,
    year: Optional[int] = None,
    employee_id: Optional[str] = None,
    name: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    query = db.query(models.Application).join(models.User, models.Application.student_id == models.User.id)
    
    if plan_id:
        query = query.filter(models.Application.plan_id == plan_id)
    if status and status != "all":
        query = query.filter(models.Application.status == status)
    if year:
        query = query.filter(models.Application.year == year)
    if employee_id:
        query = query.filter(models.User.employee_id.like(f"%{employee_id}%"))
    if name:
        query = query.filter(models.User.real_name.like(f"%{name}%"))
    
    results = query.order_by(models.Application.created_at.desc()).offset(skip).limit(limit).all()
    
    for item in results:
        item.student_name = item.student.real_name
        if item.advisor:
            item.advisor_name = item.advisor.real_name
        if item.plan:
            item.plan_name = item.plan.name
    
    return results


@router.put("/applications/{app_id}/status", response_model=schemas.ApplicationResponse)
def update_application_status(
    app_id: int,
    update_data: schemas.ApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    application = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(application, key, value)
    application.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(application)
    
    application.student_name = application.student.real_name
    if application.advisor:
        application.advisor_name = application.advisor.real_name
    if application.plan:
        application.plan_name = application.plan.name
    
    return application


@router.post("/applications/{app_id}/approval")
def approve_application(
    app_id: int,
    approval_data: schemas.ApprovalRecordCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    application = db.query(models.Application).filter(models.Application.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    record = models.ApprovalRecord(
        **approval_data.model_dump(),
        approver_id=current_user.id
    )
    db.add(record)
    
    stages = ["资料初审", "导师面试", "学员管理员审核", "预录用"]
    current_idx = stages.index(application.current_stage) if application.current_stage in stages else 0
    
    if approval_data.status == "approved":
        if current_idx < len(stages) - 1:
            application.current_stage = stages[current_idx + 1]
            application.status = "reviewing"
        else:
            application.current_stage = "已完成"
            application.status = "admitted"
            application.final_decision = "admitted"
    elif approval_data.status == "rejected":
        application.status = "rejected"
        application.final_decision = "rejected"
    
    application.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(application)
    
    from ..utils.notifications import send_application_status_notification
    send_application_status_notification(
        db, application.student_id, application.id,
        approval_data.stage, approval_data.status, current_user.id, approval_data.comment
    )
    
    return {"message": "审批成功"}


@router.post("/applications/batch-approve")
def batch_approve_applications(
    stage: str,
    status: str,
    request: schemas.BatchOperationRequest,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    from ..utils.notifications import send_application_status_notification
    
    for app_id in request.ids:
        application = db.query(models.Application).filter(models.Application.id == app_id).first()
        if application:
            record = models.ApprovalRecord(
                application_id=app_id,
                stage=stage,
                status=status,
                comment=comment,
                approver_id=current_user.id
            )
            db.add(record)
            
            stages = ["资料初审", "导师面试", "学员管理员审核", "预录用"]
            current_idx = stages.index(application.current_stage) if application.current_stage in stages else 0
            
            if status == "approved":
                if current_idx < len(stages) - 1:
                    application.current_stage = stages[current_idx + 1]
                    application.status = "reviewing"
                else:
                    application.current_stage = "已完成"
                    application.status = "admitted"
                    application.final_decision = "admitted"
            elif status == "rejected":
                application.status = "rejected"
                application.final_decision = "rejected"
            
            application.updated_at = datetime.utcnow()
            
            send_application_status_notification(
                db, application.student_id, application.id,
                stage, status, current_user.id, comment
            )
    
    db.commit()
    return {"message": f"批量审批成功，共处理{len(request.ids)}条记录"}


@router.get("/departments", response_model=List[schemas.DepartmentResponse])
def get_departments(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    return db.query(models.Department).all()


@router.post("/departments", response_model=schemas.DepartmentResponse)
def create_department(
    dept_data: schemas.DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    dept = models.Department(**dept_data.model_dump())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept


@router.get("/disciplines", response_model=List[schemas.DisciplineResponse])
def get_disciplines(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    return db.query(models.Discipline).all()


@router.post("/disciplines", response_model=schemas.DisciplineResponse)
def create_discipline(
    disc_data: schemas.DisciplineCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    disc = models.Discipline(**disc_data.model_dump())
    db.add(disc)
    db.commit()
    db.refresh(disc)
    return disc


@router.get("/mobile-stations", response_model=List[schemas.MobileStationResponse])
def get_mobile_stations(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    return db.query(models.MobileStation).all()


@router.post("/mobile-stations", response_model=schemas.MobileStationResponse)
def create_mobile_station(
    station_data: schemas.MobileStationCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin)
):
    station = models.MobileStation(**station_data.model_dump())
    db.add(station)
    db.commit()
    db.refresh(station)
    return station
