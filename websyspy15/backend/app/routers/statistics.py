from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, distinct

from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/statistics", tags=["统计分析"])


def calculate_percentage(count: int, total: int) -> float:
    return round((count / total * 100) if total > 0 else 0, 2)


@router.get("/overview", response_model=schemas.OverallStatistics)
async def get_overall_statistics(
    department: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(models.Achievement)
    
    if current_user.role == "postdoc":
        query = query.filter(models.Achievement.user_id == current_user.id)
    elif department:
        query = query.join(models.User, models.Achievement.user_id == models.User.id).filter(models.User.department == department)
    
    total_achievements = query.count()
    approved_count = query.filter(models.Achievement.status == "approved").count()
    pending_count = query.filter(models.Achievement.status == "pending").count()
    rejected_count = query.filter(models.Achievement.status == "rejected").count()
    
    dept_query = db.query(
        models.User.department,
        func.count(models.Achievement.id).label("count")
    ).join(models.Achievement, models.User.id == models.Achievement.user_id).group_by(models.User.department)
    
    if current_user.role == "postdoc":
        dept_query = dept_query.filter(models.Achievement.user_id == current_user.id)
    elif department:
        dept_query = dept_query.filter(models.User.department == department)
    
    dept_results = dept_query.all()
    dept_total = sum(r.count for r in dept_results)
    by_department = [
        schemas.StatisticsItem(
            name=r.department or "未分配",
            count=r.count,
            percentage=calculate_percentage(r.count, dept_total)
        )
        for r in dept_results
    ]
    
    type_query = db.query(
        models.AchievementType.name,
        func.count(models.Achievement.id).label("count")
    ).join(models.Achievement, models.AchievementType.id == models.Achievement.achievement_type_id).group_by(models.AchievementType.id, models.AchievementType.name)
    
    if current_user.role == "postdoc":
        type_query = type_query.filter(models.Achievement.user_id == current_user.id)
    elif department:
        type_query = type_query.join(models.User, models.Achievement.user_id == models.User.id).filter(models.User.department == department)
    
    type_results = type_query.all()
    type_total = sum(r.count for r in type_results)
    by_type = [
        schemas.StatisticsItem(
            name=r.name,
            count=r.count,
            percentage=calculate_percentage(r.count, type_total)
        )
        for r in type_results
    ]
    
    return schemas.OverallStatistics(
        total_achievements=total_achievements,
        approved_count=approved_count,
        pending_count=pending_count,
        rejected_count=rejected_count,
        by_department=by_department,
        by_type=by_type
    )


@router.get("/by-department", response_model=List[schemas.DepartmentStatistics])
async def get_statistics_by_department(
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    departments = db.query(distinct(models.User.department)).filter(
        models.User.department.isnot(None),
        models.User.role == "postdoc"
    ).all()
    
    result = []
    for (dept,) in departments:
        dept_users = db.query(models.User).filter(
            models.User.department == dept,
            models.User.role == "postdoc"
        ).all()
        
        dept_achievements = db.query(models.Achievement).join(models.User, models.Achievement.user_id == models.User.id).filter(
            models.User.department == dept
        ).all()
        
        total = len(dept_achievements)
        
        type_counts = {}
        for ach in dept_achievements:
            type_name = ach.achievement_type.name if ach.achievement_type else "未知"
            type_counts[type_name] = type_counts.get(type_name, 0) + 1
        
        by_type = [
            schemas.StatisticsItem(
                name=name,
                count=count,
                percentage=calculate_percentage(count, total)
            )
            for name, count in type_counts.items()
        ]
        
        person_counts = {}
        for ach in dept_achievements:
            user_name = ach.owner.full_name if ach.owner else "未知"
            person_counts[user_name] = person_counts.get(user_name, 0) + 1
        
        by_person = [
            schemas.StatisticsItem(
                name=name,
                count=count,
                percentage=calculate_percentage(count, total)
            )
            for name, count in person_counts.items()
        ]
        
        result.append(schemas.DepartmentStatistics(
            department=dept,
            total=total,
            by_type=by_type,
            by_person=by_person
        ))
    
    return result


@router.get("/by-person", response_model=List[schemas.PersonalStatistics])
async def get_statistics_by_person(
    department: Optional[str] = None,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(models.User).filter(models.User.role == "postdoc")
    
    if current_user.role == "postdoc":
        query = query.filter(models.User.id == current_user.id)
    elif department:
        query = query.filter(models.User.department == department)
    
    users = query.all()
    
    result = []
    for user in users:
        achievements = db.query(models.Achievement).filter(
            models.Achievement.user_id == user.id
        ).all()
        
        total = len(achievements)
        
        type_counts = {}
        for ach in achievements:
            type_name = ach.achievement_type.name if ach.achievement_type else "未知"
            type_counts[type_name] = type_counts.get(type_name, 0) + 1
        
        by_type = [
            schemas.StatisticsItem(
                name=name,
                count=count,
                percentage=calculate_percentage(count, total)
            )
            for name, count in type_counts.items()
        ]
        
        result.append(schemas.PersonalStatistics(
            user_id=user.id,
            user_name=user.full_name,
            department=user.department or "未分配",
            total=total,
            by_type=by_type
        ))
    
    return result


@router.get("/person/{user_id}", response_model=schemas.PersonalStatistics)
async def get_person_statistics(
    user_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    if current_user.role == "postdoc" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to view other's statistics")
    
    user = db.query(models.User).filter(models.User.id == user_id, models.User.role == "postdoc").first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    achievements = db.query(models.Achievement).filter(models.Achievement.user_id == user_id).all()
    total = len(achievements)
    
    type_counts = {}
    for ach in achievements:
        type_name = ach.achievement_type.name if ach.achievement_type else "未知"
        type_counts[type_name] = type_counts.get(type_name, 0) + 1
    
    by_type = [
        schemas.StatisticsItem(
            name=name,
            count=count,
            percentage=calculate_percentage(count, total)
        )
        for name, count in type_counts.items()
    ]
    
    return schemas.PersonalStatistics(
        user_id=user.id,
        user_name=user.full_name,
        department=user.department or "未分配",
        total=total,
        by_type=by_type
    )


@router.get("/departments", response_model=List[str])
async def get_all_departments(
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    departments = db.query(distinct(models.User.department)).filter(
        models.User.department.isnot(None),
        models.User.department != ""
    ).all()
    return [d[0] for d in departments]
