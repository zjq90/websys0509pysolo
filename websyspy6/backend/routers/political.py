from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..database.database import get_db
from ..database.models import User, Student, PoliticalStatusChange, Admin
from ..schemas.political_schemas import (
    PoliticalStatusChangeCreate, PoliticalStatusChangeResponse,
    PoliticalStatusStats, PoliticalStatusUpdate
)
from ..core.security import get_current_active_user, require_role

router = APIRouter(prefix="/api/political", tags=["政治面貌管理"])


@router.post("/changes", response_model=PoliticalStatusChangeResponse)
def create_political_status_change(
    change: PoliticalStatusChangeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    student = db.query(Student).filter(Student.id == change.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    old_status = student.political_status
    
    admin = db.query(Admin).filter(Admin.user_id == current_user.id).first()
    
    db_change = PoliticalStatusChange(
        **change.dict(),
        old_status=old_status,
        recorder_id=admin.id if admin else None
    )
    db.add(db_change)
    
    student.political_status = change.new_status
    student.political_status_date = change.change_date
    
    db.commit()
    db.refresh(db_change)
    return db_change


@router.get("/changes", response_model=List[PoliticalStatusChangeResponse])
def get_political_status_changes(
    student_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(PoliticalStatusChange)
    if student_id:
        query = query.filter(PoliticalStatusChange.student_id == student_id)
    return query.all()


@router.get("/students/{student_id}")
def get_student_political_status(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    changes = db.query(PoliticalStatusChange).filter(
        PoliticalStatusChange.student_id == student_id
    ).all()
    
    return {
        "student_id": student.id,
        "student_name": student.name,
        "current_status": student.political_status,
        "status_date": student.political_status_date,
        "change_history": changes
    }


@router.get("/stats", response_model=List[PoliticalStatusStats])
def get_political_status_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    stats = db.query(
        Student.political_status,
        func.count(Student.id).label("count")
    ).group_by(Student.political_status).all()
    
    return [{"status": s[0], "count": s[1]} for s in stats]


@router.put("/students/{student_id}/status")
def update_student_political_status(
    student_id: int,
    update: PoliticalStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    old_status = student.political_status
    admin = db.query(Admin).filter(Admin.user_id == current_user.id).first()
    
    db_change = PoliticalStatusChange(
        student_id=student_id,
        old_status=old_status,
        new_status=update.new_status,
        change_date=update.change_date,
        remark=update.remark,
        recorder_id=admin.id if admin else None
    )
    db.add(db_change)
    
    student.political_status = update.new_status
    student.political_status_date = update.change_date
    
    db.commit()
    return {"message": "政治面貌更新成功"}
