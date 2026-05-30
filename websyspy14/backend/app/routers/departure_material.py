from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.departure_material import DepartureMaterial
from app.models.user import User
from app.schemas.departure_material import (
    DepartureMaterialCreate, DepartureMaterialUpdate, DepartureMaterialReview, DepartureMaterialOut
)

router = APIRouter(prefix="/api/departure-materials", tags=["出站资料管理"])


@router.get("", response_model=list[DepartureMaterialOut], summary="获取出站资料列表")
def get_departure_materials(user_id: int = None, status: str = None, db: Session = Depends(get_db)):
    q = db.query(DepartureMaterial)
    if user_id:
        q = q.filter(DepartureMaterial.user_id == user_id)
    if status:
        q = q.filter(DepartureMaterial.status == status)
    items = q.order_by(DepartureMaterial.created_at.desc()).all()
    result = []
    for item in items:
        d = DepartureMaterialOut.model_validate(item)
        user = db.query(User).filter(User.id == item.user_id).first()
        d.user_name = user.name if user else ""
        result.append(d)
    return result


@router.get("/{item_id}", response_model=DepartureMaterialOut, summary="获取出站资料详情")
def get_departure_material(item_id: int, db: Session = Depends(get_db)):
    item = db.query(DepartureMaterial).filter(DepartureMaterial.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站资料不存在")
    d = DepartureMaterialOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.post("", response_model=DepartureMaterialOut, summary="创建出站资料")
def create_departure_material(data: DepartureMaterialCreate, user_id: int, db: Session = Depends(get_db)):
    item = DepartureMaterial(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    d = DepartureMaterialOut.model_validate(item)
    user = db.query(User).filter(User.id == user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}", response_model=DepartureMaterialOut, summary="更新出站资料")
def update_departure_material(item_id: int, data: DepartureMaterialUpdate, db: Session = Depends(get_db)):
    item = db.query(DepartureMaterial).filter(DepartureMaterial.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站资料不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    d = DepartureMaterialOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}/review", response_model=DepartureMaterialOut, summary="审批出站资料")
def review_departure_material(item_id: int, data: DepartureMaterialReview, reviewer: str, db: Session = Depends(get_db)):
    item = db.query(DepartureMaterial).filter(DepartureMaterial.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站资料不存在")
    item.status = data.status
    item.result_level = data.result_level
    item.review_result = data.review_result
    item.review_comment = data.review_comment
    item.reviewer = reviewer
    item.review_time = datetime.now()
    db.commit()
    db.refresh(item)
    d = DepartureMaterialOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.delete("/{item_id}", summary="删除出站资料")
def delete_departure_material(item_id: int, db: Session = Depends(get_db)):
    item = db.query(DepartureMaterial).filter(DepartureMaterial.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站资料不存在")
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
