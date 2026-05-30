from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.mid_term_report import MidTermReport
from app.models.user import User
from app.schemas.mid_term_report import (
    MidTermReportCreate, MidTermReportUpdate, MidTermReportReview, MidTermReportOut
)

router = APIRouter(prefix="/api/mid-term-reports", tags=["中期汇报管理"])


@router.get("", response_model=list[MidTermReportOut], summary="获取中期汇报列表")
def get_mid_term_reports(user_id: int = None, status: str = None, db: Session = Depends(get_db)):
    q = db.query(MidTermReport)
    if user_id:
        q = q.filter(MidTermReport.user_id == user_id)
    if status:
        q = q.filter(MidTermReport.status == status)
    items = q.order_by(MidTermReport.created_at.desc()).all()
    result = []
    for item in items:
        d = MidTermReportOut.model_validate(item)
        user = db.query(User).filter(User.id == item.user_id).first()
        d.user_name = user.name if user else ""
        result.append(d)
    return result


@router.get("/{item_id}", response_model=MidTermReportOut, summary="获取中期汇报详情")
def get_mid_term_report(item_id: int, db: Session = Depends(get_db)):
    item = db.query(MidTermReport).filter(MidTermReport.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="中期汇报不存在")
    d = MidTermReportOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.post("", response_model=MidTermReportOut, summary="创建中期汇报")
def create_mid_term_report(data: MidTermReportCreate, user_id: int, db: Session = Depends(get_db)):
    item = MidTermReport(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    d = MidTermReportOut.model_validate(item)
    user = db.query(User).filter(User.id == user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}", response_model=MidTermReportOut, summary="更新中期汇报")
def update_mid_term_report(item_id: int, data: MidTermReportUpdate, db: Session = Depends(get_db)):
    item = db.query(MidTermReport).filter(MidTermReport.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="中期汇报不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    d = MidTermReportOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}/review", response_model=MidTermReportOut, summary="审批中期汇报")
def review_mid_term_report(item_id: int, data: MidTermReportReview, reviewer: str, db: Session = Depends(get_db)):
    item = db.query(MidTermReport).filter(MidTermReport.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="中期汇报不存在")
    item.status = data.status
    item.result_level = data.result_level
    item.review_result = data.review_result
    item.review_comment = data.review_comment
    item.reviewer = reviewer
    item.review_time = datetime.now()
    db.commit()
    db.refresh(item)
    d = MidTermReportOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.delete("/{item_id}", summary="删除中期汇报")
def delete_mid_term_report(item_id: int, db: Session = Depends(get_db)):
    item = db.query(MidTermReport).filter(MidTermReport.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="中期汇报不存在")
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
