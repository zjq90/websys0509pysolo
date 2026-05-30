"""
博士后进出站管理系统 - 出站条件判断路由
处理出站条件的设置和达标判断
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import (
    ExitRequirement, ExitRequirementRecord, PostdocProfile, User,
    Assessment, ResearchProject
)
from app.schemas.schemas import (
    ExitRequirementCreate, ExitRequirementUpdate, ExitRequirementResponse,
    ExitRequirementRecordCreate, ExitRequirementRecordUpdate, ExitRequirementRecordResponse,
    MessageResponse
)

router = APIRouter(prefix="/api/exit-requirements", tags=["出站条件管理"])


# ==================== 出站条件设置 ====================

@router.get("/", response_model=list[ExitRequirementResponse], summary="获取出站条件列表")
def get_requirements(is_active: bool = None, db: Session = Depends(get_db)):
    """获取出站条件列表"""
    query = db.query(ExitRequirement)
    if is_active is not None:
        query = query.filter(ExitRequirement.is_active == is_active)
    return query.order_by(ExitRequirement.created_at.desc()).all()


@router.post("/", response_model=ExitRequirementResponse, summary="创建出站条件")
def create_requirement(req_data: ExitRequirementCreate, db: Session = Depends(get_db)):
    """创建出站条件"""
    requirement = ExitRequirement(**req_data.model_dump())
    db.add(requirement)
    db.commit()
    db.refresh(requirement)
    return requirement


@router.put("/{req_id}", response_model=ExitRequirementResponse, summary="更新出站条件")
def update_requirement(req_id: int, req_data: ExitRequirementUpdate, db: Session = Depends(get_db)):
    """更新出站条件"""
    requirement = db.query(ExitRequirement).filter(ExitRequirement.id == req_id).first()
    if not requirement:
        raise HTTPException(status_code=404, detail="出站条件不存在")

    update_data = req_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(requirement, key, value)
    db.commit()
    db.refresh(requirement)
    return requirement


@router.delete("/{req_id}", response_model=MessageResponse, summary="删除出站条件")
def delete_requirement(req_id: int, db: Session = Depends(get_db)):
    """删除出站条件"""
    requirement = db.query(ExitRequirement).filter(ExitRequirement.id == req_id).first()
    if not requirement:
        raise HTTPException(status_code=404, detail="出站条件不存在")
    db.delete(requirement)
    db.commit()
    return MessageResponse(message="出站条件已删除")


# ==================== 出站条件达成记录 ====================

@router.get("/records/{user_id}", summary="获取用户出站条件达成情况")
def get_user_records(user_id: int, db: Session = Depends(get_db)):
    """获取指定博士后的出站条件达成记录"""
    records = db.query(ExitRequirementRecord, ExitRequirement.name, ExitRequirement.requirement_type, ExitRequirement.min_count).join(
        ExitRequirement, ExitRequirementRecord.requirement_id == ExitRequirement.id
    ).filter(ExitRequirementRecord.user_id == user_id).all()

    items = []
    for record, name, req_type, min_count in records:
        item = ExitRequirementRecordResponse.model_validate(record)
        item.requirement_name = name
        item.requirement_type = req_type
        item.min_count = min_count
        items.append(item)

    return items


@router.post("/records", response_model=ExitRequirementRecordResponse, summary="创建出站条件达成记录")
def create_record(record_data: ExitRequirementRecordCreate, user_id: int = Query(...), db: Session = Depends(get_db)):
    """创建出站条件达成记录"""
    requirement = db.query(ExitRequirement).filter(ExitRequirement.id == record_data.requirement_id).first()
    if not requirement:
        raise HTTPException(status_code=404, detail="出站条件不存在")

    is_qualified = record_data.completed_count >= requirement.min_count

    record = ExitRequirementRecord(
        user_id=user_id,
        requirement_id=record_data.requirement_id,
        completed_count=record_data.completed_count,
        evidence=record_data.evidence,
        is_qualified=is_qualified,
        remark=record_data.remark
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    response = ExitRequirementRecordResponse.model_validate(record)
    response.requirement_name = requirement.name
    response.requirement_type = requirement.requirement_type
    response.min_count = requirement.min_count
    return response


@router.put("/records/{record_id}", response_model=ExitRequirementRecordResponse, summary="更新出站条件达成记录")
def update_record(record_id: int, record_data: ExitRequirementRecordUpdate, db: Session = Depends(get_db)):
    """更新出站条件达成记录"""
    record = db.query(ExitRequirementRecord).filter(ExitRequirementRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    update_data = record_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)

    requirement = db.query(ExitRequirement).filter(ExitRequirement.id == record.requirement_id).first()
    if requirement and record.completed_count is not None:
        record.is_qualified = record.completed_count >= requirement.min_count

    db.commit()
    db.refresh(record)

    response = ExitRequirementRecordResponse.model_validate(record)
    if requirement:
        response.requirement_name = requirement.name
        response.requirement_type = requirement.requirement_type
        response.min_count = requirement.min_count
    return response


@router.delete("/records/{record_id}", response_model=MessageResponse, summary="删除出站条件达成记录")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    """删除出站条件达成记录"""
    record = db.query(ExitRequirementRecord).filter(ExitRequirementRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="记录已删除")


def _count_actual(user_id: int, req_type: str, db: Session) -> int:
    """根据条件类型，自动从对应业务表中统计实际完成数量"""
    if req_type == "assessment":
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
        if not profile:
            return 0
        return db.query(Assessment).filter(
            Assessment.user_id == user_id,
            Assessment.status == "passed"
        ).count()

    if req_type == "project":
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
        if not profile:
            return 0
        return db.query(ResearchProject).filter(
            ResearchProject.profile_id == profile.id
        ).count()

    if req_type == "paper":
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
        if not profile:
            return 0
        record = db.query(ExitRequirementRecord).filter(
            ExitRequirementRecord.user_id == user_id,
            ExitRequirement.requirement_type == "paper"
        ).join(ExitRequirement, ExitRequirementRecord.requirement_id == ExitRequirement.id).first()
        if record and record.completed_count and record.completed_count > 0:
            return record.completed_count
        return 0

    if req_type == "patent":
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
        if not profile:
            return 0
        record = db.query(ExitRequirementRecord).filter(
            ExitRequirementRecord.user_id == user_id,
            ExitRequirement.requirement_type == "patent"
        ).join(ExitRequirement, ExitRequirementRecord.requirement_id == ExitRequirement.id).first()
        if record and record.completed_count and record.completed_count > 0:
            return record.completed_count
        return 0

    record = db.query(ExitRequirementRecord).filter(
        ExitRequirementRecord.user_id == user_id,
        ExitRequirement.requirement_type == req_type
    ).join(ExitRequirement, ExitRequirementRecord.requirement_id == ExitRequirement.id).first()
    return record.completed_count if record and record.completed_count else 0


@router.get("/check/{user_id}", summary="检查是否达到出站要求")
def check_exit_qualification(user_id: int, db: Session = Depends(get_db)):
    """根据设置条件，判断博士后是否达到出站要求"""
    active_requirements = db.query(ExitRequirement).filter(ExitRequirement.is_active == True).all()
    if not active_requirements:
        return {
            "qualified": True,
            "message": "未设置出站条件，默认满足出站要求",
            "details": []
        }

    details = []
    all_qualified = True

    for req in active_requirements:
        completed = _count_actual(user_id, req.requirement_type, db)
        is_qualified = completed >= req.min_count

        if not is_qualified:
            all_qualified = False

        details.append({
            "requirement_id": req.id,
            "requirement_name": req.name,
            "requirement_type": req.requirement_type,
            "min_count": req.min_count,
            "completed_count": completed,
            "is_qualified": is_qualified
        })

    return {
        "qualified": all_qualified,
        "message": "恭喜！您已满足所有出站条件" if all_qualified else "您尚未满足所有出站条件，请继续完善",
        "details": details
    }
