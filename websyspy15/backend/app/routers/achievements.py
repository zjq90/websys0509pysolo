from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/achievements", tags=["成果管理"])


@router.get("/types", response_model=List[schemas.AchievementTypeResponse])
async def get_achievement_types(
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    types = db.query(models.AchievementType).filter(models.AchievementType.is_active == True).all()
    return types


@router.post("/types", response_model=schemas.AchievementTypeResponse, status_code=status.HTTP_201_CREATED)
async def create_achievement_type(
    type_in: schemas.AchievementTypeCreate,
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    db_type = db.query(models.AchievementType).filter(models.AchievementType.code == type_in.code).first()
    if db_type:
        raise HTTPException(status_code=400, detail="Achievement type code already exists")
    db_type = models.AchievementType(**type_in.dict())
    db.add(db_type)
    db.commit()
    db.refresh(db_type)
    return db_type


@router.get("", response_model=List[schemas.AchievementResponse])
async def get_achievements(
    user_id: Optional[int] = None,
    achievement_type_id: Optional[int] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(models.Achievement)
    
    if current_user.role == "postdoc":
        query = query.filter(models.Achievement.user_id == current_user.id)
    elif user_id:
        query = query.filter(models.Achievement.user_id == user_id)
    
    if achievement_type_id:
        query = query.filter(models.Achievement.achievement_type_id == achievement_type_id)
    if status:
        query = query.filter(models.Achievement.status == status)
    
    achievements = query.order_by(models.Achievement.created_at.desc()).offset(skip).limit(limit).all()
    return achievements


@router.get("/{achievement_id}", response_model=schemas.AchievementResponse)
async def get_achievement(
    achievement_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    achievement = db.query(models.Achievement).filter(models.Achievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="Achievement not found")
    
    if current_user.role == "postdoc" and achievement.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this achievement")
    
    return achievement


@router.post("", response_model=schemas.AchievementResponse, status_code=status.HTTP_201_CREATED)
async def create_achievement(
    achievement_in: schemas.AchievementCreate,
    current_user: models.User = Depends(auth.require_postdoc),
    db: Session = Depends(get_db)
):
    achievement_type = db.query(models.AchievementType).filter(
        models.AchievementType.id == achievement_in.achievement_type_id,
        models.AchievementType.is_active == True
    ).first()
    if not achievement_type:
        raise HTTPException(status_code=400, detail="Invalid achievement type")
    
    achievement = models.Achievement(
        user_id=current_user.id,
        **achievement_in.dict()
    )
    db.add(achievement)
    db.commit()
    db.refresh(achievement)
    return achievement


@router.put("/{achievement_id}", response_model=schemas.AchievementResponse)
async def update_achievement(
    achievement_id: int,
    achievement_update: schemas.AchievementUpdate,
    current_user: models.User = Depends(auth.require_postdoc),
    db: Session = Depends(get_db)
):
    achievement = db.query(models.Achievement).filter(models.Achievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="Achievement not found")
    
    if achievement.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this achievement")
    
    if not achievement.is_editable:
        raise HTTPException(status_code=400, detail="Achievement has been approved and cannot be edited")
    
    if achievement_update.title:
        achievement.title = achievement_update.title
    if achievement_update.content:
        achievement.content = achievement_update.content
    
    db.commit()
    db.refresh(achievement)
    return achievement


@router.post("/{achievement_id}/submit", response_model=schemas.AchievementResponse)
async def submit_achievement_for_approval(
    achievement_id: int,
    current_user: models.User = Depends(auth.require_postdoc),
    db: Session = Depends(get_db)
):
    achievement = db.query(models.Achievement).filter(models.Achievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="Achievement not found")
    
    if achievement.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to submit this achievement")
    
    if achievement.status != "pending":
        raise HTTPException(status_code=400, detail="Achievement already submitted or processed")
    
    achievement.status = "pending"
    achievement.application_time = datetime.utcnow()
    
    db.commit()
    db.refresh(achievement)
    return achievement


@router.post("/{achievement_id}/approve", response_model=schemas.AchievementResponse)
async def approve_achievement(
    achievement_id: int,
    action: schemas.ApprovalAction,
    current_user: models.User = Depends(auth.require_approval_permission),
    db: Session = Depends(get_db)
):
    achievement = db.query(models.Achievement).filter(models.Achievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="Achievement not found")
    
    if achievement.status != "pending":
        raise HTTPException(status_code=400, detail="Achievement is not pending approval")
    
    achievement.status = action.status
    achievement.approval_time = datetime.utcnow()
    achievement.approver_id = current_user.id
    achievement.approval_comment = action.comment
    achievement.is_editable = action.status != "approved"
    
    approval = models.Approval(
        applicant_id=achievement.user_id,
        approver_id=current_user.id,
        achievement_id=achievement.id,
        approval_type="achievement",
        status=action.status,
        comment=action.comment
    )
    db.add(approval)
    
    db.commit()
    db.refresh(achievement)
    return achievement


@router.delete("/{achievement_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_achievement(
    achievement_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    achievement = db.query(models.Achievement).filter(models.Achievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="Achievement not found")
    
    if current_user.role == "postdoc":
        if achievement.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized to delete this achievement")
        if not achievement.is_editable:
            raise HTTPException(status_code=400, detail="Approved achievement cannot be deleted")
    
    db.delete(achievement)
    db.commit()
    return None
