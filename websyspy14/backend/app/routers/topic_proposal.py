from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.topic_proposal import TopicProposal
from app.models.user import User
from app.schemas.topic_proposal import (
    TopicProposalCreate, TopicProposalUpdate, TopicProposalReview, TopicProposalOut
)

router = APIRouter(prefix="/api/topic-proposals", tags=["开题管理"])


@router.get("", response_model=list[TopicProposalOut], summary="获取开题申请列表")
def get_topic_proposals(user_id: int = None, status: str = None, db: Session = Depends(get_db)):
    q = db.query(TopicProposal)
    if user_id:
        q = q.filter(TopicProposal.user_id == user_id)
    if status:
        q = q.filter(TopicProposal.status == status)
    items = q.order_by(TopicProposal.created_at.desc()).all()
    result = []
    for item in items:
        d = TopicProposalOut.model_validate(item)
        user = db.query(User).filter(User.id == item.user_id).first()
        d.user_name = user.name if user else ""
        result.append(d)
    return result


@router.get("/{item_id}", response_model=TopicProposalOut, summary="获取开题申请详情")
def get_topic_proposal(item_id: int, db: Session = Depends(get_db)):
    item = db.query(TopicProposal).filter(TopicProposal.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="开题申请不存在")
    d = TopicProposalOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.post("", response_model=TopicProposalOut, summary="创建开题申请")
def create_topic_proposal(data: TopicProposalCreate, user_id: int, db: Session = Depends(get_db)):
    item = TopicProposal(**data.model_dump(), user_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    d = TopicProposalOut.model_validate(item)
    user = db.query(User).filter(User.id == user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}", response_model=TopicProposalOut, summary="更新开题申请")
def update_topic_proposal(item_id: int, data: TopicProposalUpdate, db: Session = Depends(get_db)):
    item = db.query(TopicProposal).filter(TopicProposal.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="开题申请不存在")
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    d = TopicProposalOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.put("/{item_id}/review", response_model=TopicProposalOut, summary="审批开题申请")
def review_topic_proposal(item_id: int, data: TopicProposalReview, reviewer: str, db: Session = Depends(get_db)):
    item = db.query(TopicProposal).filter(TopicProposal.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="开题申请不存在")
    item.status = data.status
    item.review_result = data.review_result
    item.review_comment = data.review_comment
    item.reviewer = reviewer
    item.review_time = datetime.now()
    db.commit()
    db.refresh(item)
    d = TopicProposalOut.model_validate(item)
    user = db.query(User).filter(User.id == item.user_id).first()
    d.user_name = user.name if user else ""
    return d


@router.delete("/{item_id}", summary="删除开题申请")
def delete_topic_proposal(item_id: int, db: Session = Depends(get_db)):
    item = db.query(TopicProposal).filter(TopicProposal.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="开题申请不存在")
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
