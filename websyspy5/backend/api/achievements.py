
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime
import os
from database.session import get_db
from database.models import ResearchAchievement, Student, User
from schemas.schemas import (
    ResearchAchievementCreate, ResearchAchievementUpdate, ResearchAchievementResponse,
    UserRole
)
from core.security import require_role, get_current_active_user

router = APIRouter(prefix="/achievements", tags=["科研成果"])

UPLOAD_DIR = "uploads/achievements"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/", response_model=ResearchAchievementResponse, status_code=status.HTTP_201_CREATED)
def create_achievement(
    achievement: ResearchAchievementCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT, UserRole.ADMIN]))
):
    db_achievement = ResearchAchievement(**achievement.dict())
    db.add(db_achievement)
    db.commit()
    db.refresh(db_achievement)
    return db_achievement


@router.get("/", response_model=List[ResearchAchievementResponse])
def get_achievements(
    skip: int = 0,
    limit: int = 100,
    student_id: Optional[int] = None,
    achievement_type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(ResearchAchievement)
    if student_id:
        query = query.filter(ResearchAchievement.student_id == student_id)
    if achievement_type:
        query = query.filter(ResearchAchievement.achievement_type == achievement_type)
    if status:
        query = query.filter(ResearchAchievement.status == status)
    
    achievements = query.offset(skip).limit(limit).all()
    return achievements


@router.get("/my-achievements")
def get_my_achievements(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT]))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="未找到学生信息")
    
    achievements = db.query(ResearchAchievement).filter(ResearchAchievement.student_id == student.id).all()
    return achievements


@router.get("/{achievement_id}", response_model=ResearchAchievementResponse)
def get_achievement(
    achievement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    achievement = db.query(ResearchAchievement).filter(ResearchAchievement.id == achievement_id).first()
    if not achievement:
        raise HTTPException(status_code=404, detail="科研成果不存在")
    return achievement


@router.put("/{achievement_id}", response_model=ResearchAchievementResponse)
def update_achievement(
    achievement_id: int,
    achievement_update: ResearchAchievementUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_achievement = db.query(ResearchAchievement).filter(ResearchAchievement.id == achievement_id).first()
    if not db_achievement:
        raise HTTPException(status_code=404, detail="科研成果不存在")
    
    update_data = achievement_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_achievement, key, value)
    
    db.commit()
    db.refresh(db_achievement)
    return db_achievement


@router.delete("/{achievement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_achievement(
    achievement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_achievement = db.query(ResearchAchievement).filter(ResearchAchievement.id == achievement_id).first()
    if not db_achievement:
        raise HTTPException(status_code=404, detail="科研成果不存在")
    
    db.delete(db_achievement)
    db.commit()
    return None


@router.post("/{achievement_id}/review")
def review_achievement(
    achievement_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    db_achievement = db.query(ResearchAchievement).filter(ResearchAchievement.id == achievement_id).first()
    if not db_achievement:
        raise HTTPException(status_code=404, detail="科研成果不存在")
    
    db_achievement.status = "approved" if approved else "rejected"
    db_achievement.reviewer = current_user.username
    db_achievement.review_date = date.today()
    db_achievement.review_comment = comment
    
    db.commit()
    return {"message": "审核完成"}


@router.post("/{achievement_id}/upload")
async def upload_achievement_file(
    achievement_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT, UserRole.ADMIN]))
):
    db_achievement = db.query(ResearchAchievement).filter(ResearchAchievement.id == achievement_id).first()
    if not db_achievement:
        raise HTTPException(status_code=404, detail="科研成果不存在")
    
    file_ext = os.path.splitext(file.filename)[1]
    new_filename = f"achievement_{achievement_id}_{int(datetime.now().timestamp())}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, new_filename)
    
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    
    db_achievement.file_path = file_path
    db.commit()
    return {"message": "文件上传成功", "file_path": file_path}
