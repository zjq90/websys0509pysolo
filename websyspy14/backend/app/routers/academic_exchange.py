from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.academic_exchange import AcademicExchange
from app.models.user import User
from app.schemas.academic_exchange import (
    AcademicExchangeCreate, AcademicExchangeUpdate, AcademicExchangeReview, AcademicExchangeOut
)

router = APIRouter(prefix="/api/academic-exchanges", tags=["学术交流项目管理"])


@router.get("", response_model=list[AcademicExchangeOut], summary="获取学术交流项目列表")
def get_academic_exchanges(user_id: int = None, status: str = None, project_type: str = None, db: Session = Depends(get_db)):
    q = db.query(AcademicExchange)
    if user_id:
        q = q.filter(AcademicExchange.user_id == user_id)
    if status:
        q = q.filter(AcademicExchange.status == status)
    if project_type:
        q = q.filter(AcademicExchange.project_type == project_type)
    items = q.order_by(AcademicExchange.created_at.desc()).all()
    result = []
    for item in items:
        d = AcademicExchangeOut.model_validate(item)
        user = db.query(User).filter(User.id == item.user_id).first()
        d.user_name = user.name if user else ""
        result.append(d)
    return result


@router.get("/statistics", summary="学术交流项目统计")
def get_exchange_statistics(db: Session = Depends(get_db)):
    total = db.query(func.count(AcademicExchange.id)).scalar()
    by_type = db.query(AcademicExchange.project_type, func.count(AcademicExchange.id)).group_by(AcademicExchange.project_type).all()
    by_status = db.query(AcademicExchange.status, func.count(AcademicExchange.id)).group_by(AcademicExchange.status).all()
    return {
        "total": total,
        "by_type": {t: c for t, c in by_type if t},
        "by_status": {s: c for s, c in by_status if s}
    }


@router.get("/{item_id}", response_model=AcademicExchangeOut, summary="获取学术交流项目详情")
def get_academic_exchange(item_id: int, db: Session = Depends(get_db)):
    item = db.query(AcademicExchange).filter(AcademicExchange.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术交流项目不存在")
    d = AcademicExchangeOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.post("", response_model=AcademicExchangeOut, summary="创建学术交流项目")
def create_academic_exchange(data: AcademicExchangeCreate, user_id: int, db: Session = Depends(get_db)):
    item = AcademicExchange(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    d = AcademicExchangeOut.model_validate(item)
    user = db.query(User).filter(User.id == user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}", response_model=AcademicExchangeOut, summary="更新学术交流项目")
def update_academic_exchange(item_id: int, data: AcademicExchangeUpdate, db: Session = Depends(get_db)):
    item = db.query(AcademicExchange).filter(AcademicExchange.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术交流项目不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    d = AcademicExchangeOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}/review", response_model=AcademicExchangeOut, summary="审批学术交流项目")
def review_academic_exchange(item_id: int, data: AcademicExchangeReview, reviewer: str, db: Session = Depends(get_db)):
    item = db.query(AcademicExchange).filter(AcademicExchange.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术交流项目不存在")
    item.status = data.status
    item.review_result = data.review_result
    item.review_comment = data.review_comment
    item.reviewer = reviewer
    item.review_time = datetime.now()
    db.commit()
    db.refresh(item)
    d = AcademicExchangeOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.delete("/{item_id}", summary="删除学术交流项目")
def delete_academic_exchange(item_id: int, db: Session = Depends(get_db)):
    item = db.query(AcademicExchange).filter(AcademicExchange.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="学术交流项目不存在")
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
