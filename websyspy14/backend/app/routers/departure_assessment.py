from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.departure_assessment import DepartureAssessment, DepartureAssessmentMember
from app.models.user import User
from app.schemas.departure_assessment import (
    DepartureAssessmentCreate, DepartureAssessmentUpdate, DepartureAssessmentOut, DepartureAssessmentMemberOut
)

router = APIRouter(prefix="/api/departure-assessments", tags=["出站考核管理"])


@router.get("", response_model=list[DepartureAssessmentOut], summary="获取出站考核列表")
def get_departure_assessments(completion_status: str = None, db: Session = Depends(get_db)):
    q = db.query(DepartureAssessment)
    if completion_status:
        q = q.filter(DepartureAssessment.completion_status == completion_status)
    items = q.order_by(DepartureAssessment.created_at.desc()).all()
    result = []
    for item in items:
        d = DepartureAssessmentOut.model_validate(item)
        members = db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item.id).all()
        d.members = [DepartureAssessmentMemberOut.model_validate(m) for m in members]
        result.append(d)
    return result


@router.get("/{item_id}", response_model=DepartureAssessmentOut, summary="获取出站考核详情")
def get_departure_assessment(item_id: int, db: Session = Depends(get_db)):
    item = db.query(DepartureAssessment).filter(DepartureAssessment.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站考核不存在")
    d = DepartureAssessmentOut.model_validate(item)
    members = db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item.id).all()
    d.members = [DepartureAssessmentMemberOut.model_validate(m) for m in members]
    return d


@router.post("", response_model=DepartureAssessmentOut, summary="创建出站考核任务")
def create_departure_assessment(data: DepartureAssessmentCreate, db: Session = Depends(get_db)):
    member_ids = data.member_ids or []
    create_data = data.model_dump(exclude={"member_ids"})
    item = DepartureAssessment(**create_data)
    db.add(item)
    db.commit()
    db.refresh(item)
    for uid in member_ids:
        user = db.query(User).filter(User.id == uid).first()
        member = DepartureAssessmentMember(
            assessment_id=item.id,
            user_id=uid,
            user_name=user.name if user else "",
            target_status=data.target_type
        )
        db.add(member)
    db.commit()
    d = DepartureAssessmentOut.model_validate(item)
    members = db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item.id).all()
    d.members = [DepartureAssessmentMemberOut.model_validate(m) for m in members]
    return d


@router.put("/{item_id}", response_model=DepartureAssessmentOut, summary="更新出站考核")
def update_departure_assessment(item_id: int, data: DepartureAssessmentUpdate, db: Session = Depends(get_db)):
    item = db.query(DepartureAssessment).filter(DepartureAssessment.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站考核不存在")
    member_ids = data.member_ids
    update_data = data.model_dump(exclude_unset=True, exclude={"member_ids"})
    for k, v in update_data.items():
        setattr(item, k, v)
    if member_ids is not None:
        db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item_id).delete()
        for uid in member_ids:
            user = db.query(User).filter(User.id == uid).first()
            member = DepartureAssessmentMember(
                assessment_id=item_id,
                user_id=uid,
                user_name=user.name if user else "",
                target_status=item.target_type
            )
            db.add(member)
    db.commit()
    db.refresh(item)
    d = DepartureAssessmentOut.model_validate(item)
    members = db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item.id).all()
    d.members = [DepartureAssessmentMemberOut.model_validate(m) for m in members]
    return d


@router.delete("/{item_id}", summary="删除出站考核")
def delete_departure_assessment(item_id: int, db: Session = Depends(get_db)):
    item = db.query(DepartureAssessment).filter(DepartureAssessment.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="出站考核不存在")
    db.query(DepartureAssessmentMember).filter(DepartureAssessmentMember.assessment_id == item_id).delete()
    db.delete(item)
    db.commit()
    return {"message": "删除成功"}
