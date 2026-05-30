from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.academic_seminar import AcademicSeminar
from app.models.user import User
from app.schemas.academic_seminar import (
    AcademicSeminarCreate, AcademicSeminarUpdate, AcademicSeminarReview, AcademicSeminarOut
)

router = APIRouter(prefix="/api/academic-seminars", tags=["学术报告会管理"])


@router.get("", response_model=list[AcademicSeminarOut], summary="获取学术报告会列表")
def get_academic_seminars(user_id: int = None, status: str = None, approval_status: str = None, db: Session = Depends(get_db)):
    q = db.query(AcademicSeminar)
    if user_id:
        q = q.filter(AcademicSeminar.user_id == user_id)
    if status:
        q = q.filter(AcademicSeminar.status == status)
    if approval_status:
        q = q.filter(AcademicSeminar.approval_status == approval_status)
    items = q.order_by(AcademicSeminar.created_at.desc()).all()
    result = []
    for item in items:
        d = AcademicSeminarOut.model_validate(item)
        user = db.query(User).filter(User.id == item.user_id).first()
        d.user_name = user.name if user else ""
        result.append(d)
    return result


@router.get("/summary", summary="个人学术报告会个数汇总")
def get_seminar_summary(user_id: int, db: Session = Depends(get_db)):
    total = db.query(func.count(AcademicSeminar.id)).filter(AcademicSeminar.user_id == user_id).scalar()
    not_started = db.query(func.count(AcademicSeminar.id)).filter(AcademicSeminar.user_id == user_id, AcademicSeminar.status == "not_started").scalar()
    in_progress = db.query(func.count(AcademicSeminar.id)).filter(AcademicSeminar.user_id == user_id, AcademicSeminar.status == "in_progress").scalar()
    completed = db.query(func.count(AcademicSeminar.id)).filter(AcademicSeminar.user_id == user_id, AcademicSeminar.status == "completed").scalar()
    return {"total": total, "not_started": not_started, "in_progress": in_progress, "completed": completed}


@router.get("/{item_id}", response_model=AcademicSeminarOut, summary="获取学术报告会详情")
def get_academic_seminar(item_id: int, db: Session = Depends(get_db)):
    item = db.query(AcademicSeminar).filter(AcademicSeminar.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术报告会不存在")
    d = AcademicSeminarOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.post("", response_model=AcademicSeminarOut, summary="创建学术报告会")
def create_academic_seminar(data: AcademicSeminarCreate, user_id: int, db: Session = Depends(get_db)):
    item = AcademicSeminar(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    d = AcademicSeminarOut.model_validate(item)
    user = db.query(User).filter(User.id == user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}", response_model=AcademicSeminarOut, summary="更新学术报告会")
def update_academic_seminar(item_id: int, data: AcademicSeminarUpdate, db: Session = Depends(get_db)):
    item = db.query(AcademicSeminar).filter(AcademicSeminar.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术报告会不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    d = AcademicSeminarOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}/review", response_model=AcademicSeminarOut, summary="审批学术报告会")
def review_academic_seminar(item_id: int, data: AcademicSeminarReview, reviewer: str, db: Session = Depends(get_db)):
    item = db.query(AcademicSeminar).filter(AcademicSeminar.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术报告会不存在")
    item.approval_status = data.approval_status
    item.review_comment = data.review_comment
    item.reviewer = reviewer
    item.review_time = datetime.now()
    db.commit()
    db.refresh(item)
    d = AcademicSeminarOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.delete("/{item_id}", summary="删除学术报告会")
def delete_academic_seminar(item_id: int, db: Session = Depends(get_db)):
    item = db.query(AcademicSeminar).filter(AcademicSeminar.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术报告会不存在")
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
