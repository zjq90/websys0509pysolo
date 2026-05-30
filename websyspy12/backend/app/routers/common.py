from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from datetime import datetime

from ..database import get_db
from .. import models, schemas
from ..utils.security import get_current_user
from ..utils.notifications import (
    get_user_notifications,
    get_unread_count,
    mark_notification_read,
    mark_all_notifications_read,
    send_notification
)

router = APIRouter(prefix="/api/common", tags=["公共接口"])


@router.get("/notifications", response_model=List[schemas.NotificationResponse])
def get_notifications(
    unread_only: bool = False,
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_user_notifications(db, current_user.id, skip, limit, unread_only)


@router.get("/notifications/unread-count")
def get_notifications_unread_count(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return {"unread_count": get_unread_count(db, current_user.id)}


@router.put("/notifications/{notification_id}/read")
def mark_notification_as_read(
    notification_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    notification = mark_notification_read(db, notification_id, current_user.id)
    if not notification:
        raise HTTPException(status_code=404, detail="通知不存在")
    return {"message": "标记成功"}


@router.put("/notifications/read-all")
def mark_all_notifications_as_read(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    mark_all_notifications_read(db, current_user.id)
    return {"message": "全部标记为已读"}


@router.post("/notifications/send")
def send_new_notification(
    notification_data: schemas.NotificationCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="无权限发送通知")
    
    notification = send_notification(
        db,
        notification_data.user_id,
        notification_data.type,
        notification_data.title,
        notification_data.content,
        notification_data.sender_id or current_user.id,
        notification_data.related_type,
        notification_data.related_id
    )
    return notification


@router.get("/departments")
def get_departments_list(
    db: Session = Depends(get_db)
):
    departments = db.query(models.Department).all()
    return [{"id": d.id, "name": d.name, "code": d.code} for d in departments]


@router.get("/disciplines")
def get_disciplines_list(
    db: Session = Depends(get_db)
):
    disciplines = db.query(models.Discipline).all()
    return [{"id": d.id, "name": d.name, "code": d.code} for d in disciplines]


@router.get("/mobile-stations")
def get_mobile_stations_list(
    type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.MobileStation)
    if type:
        query = query.filter(models.MobileStation.type == type)
    stations = query.all()
    return [{"id": s.id, "name": s.name, "code": s.code, "type": s.type} for s in stations]


@router.get("/portal/plans")
def get_portal_plans(
    year: Optional[int] = None,
    type: Optional[str] = None,
    discipline: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.RecruitmentPlan).filter(models.RecruitmentPlan.is_published == True)
    
    if year:
        query = query.filter(models.RecruitmentPlan.year == year)
    if type and type != "all":
        query = query.filter(models.RecruitmentPlan.type == type)
    
    plans = query.order_by(models.RecruitmentPlan.created_at.desc()).all()
    
    result = []
    for plan in plans:
        advisors = []
        for pa in plan.plan_advisors:
            recruitment = pa.recruitment
            if recruitment and recruitment.status == "approved":
                advisor = recruitment.advisor
                profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == advisor.id).first()
                
                if discipline and profile and discipline not in (profile.discipline or ""):
                    continue
                
                advisors.append({
                    "id": pa.id,
                    "recruitment_id": recruitment.id,
                    "advisor_id": advisor.id,
                    "advisor_name": advisor.real_name,
                    "department": profile.department if profile else None,
                    "discipline": profile.discipline if profile else None,
                    "research_area": profile.research_area if profile else None,
                    "planned_quota": pa.planned_quota,
                    "research_projects": recruitment.research_projects,
                    "recruitment_requirements": recruitment.recruitment_requirements,
                    "type": recruitment.type
                })
        
        if not discipline or advisors:
            result.append({
                "id": plan.id,
                "name": plan.name,
                "type": plan.type,
                "year": plan.year,
                "start_date": plan.start_date.isoformat() if plan.start_date else None,
                "end_date": plan.end_date.isoformat() if plan.end_date else None,
                "description": plan.description,
                "published_at": plan.published_at.isoformat() if plan.published_at else None,
                "advisors": advisors
            })
    
    return result


@router.get("/portal/plans/{plan_id}")
def get_portal_plan_detail(
    plan_id: int,
    db: Session = Depends(get_db)
):
    plan = db.query(models.RecruitmentPlan).filter(
        models.RecruitmentPlan.id == plan_id,
        models.RecruitmentPlan.is_published == True
    ).first()
    
    if not plan:
        raise HTTPException(status_code=404, detail="招录计划不存在")
    
    advisors = []
    for pa in plan.plan_advisors:
        recruitment = pa.recruitment
        if recruitment and recruitment.status == "approved":
            advisor = recruitment.advisor
            profile = db.query(models.AdvisorProfile).filter(models.AdvisorProfile.user_id == advisor.id).first()
            advisors.append({
                "id": pa.id,
                "recruitment_id": recruitment.id,
                "advisor_id": advisor.id,
                "advisor_name": advisor.real_name,
                "advisor_title": advisor.title,
                "department": profile.department if profile else None,
                "discipline": profile.discipline if profile else None,
                "research_area": profile.research_area if profile else None,
                "mobile_station": profile.mobile_station if profile else None,
                "planned_quota": pa.planned_quota,
                "research_projects": recruitment.research_projects,
                "recruitment_requirements": recruitment.recruitment_requirements,
                "type": recruitment.type
            })
    
    return {
        "id": plan.id,
        "name": plan.name,
        "type": plan.type,
        "year": plan.year,
        "start_date": plan.start_date.isoformat() if plan.start_date else None,
        "end_date": plan.end_date.isoformat() if plan.end_date else None,
        "description": plan.description,
        "published_at": plan.published_at.isoformat() if plan.published_at else None,
        "advisors": advisors
    }


@router.get("/portal/years")
def get_portal_years(
    db: Session = Depends(get_db)
):
    years = db.query(models.RecruitmentPlan.year).filter(
        models.RecruitmentPlan.is_published == True
    ).distinct().order_by(models.RecruitmentPlan.year.desc()).all()
    return [y[0] for y in years]


@router.get("/portal/filters")
def get_portal_filters(
    db: Session = Depends(get_db)
):
    years = db.query(models.RecruitmentPlan.year).filter(
        models.RecruitmentPlan.is_published == True
    ).distinct().order_by(models.RecruitmentPlan.year.desc()).all()
    
    disciplines = db.query(models.AdvisorProfile.discipline).filter(
        models.AdvisorProfile.discipline.isnot(None),
        models.AdvisorProfile.discipline != ""
    ).distinct().all()
    
    return {
        "years": [y[0] for y in years],
        "disciplines": [d[0] for d in disciplines if d[0]]
    }
