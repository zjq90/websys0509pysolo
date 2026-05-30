"""
博士后进出站管理系统 - 考核管理路由
处理考核设置、考核记录的CRUD操作
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import AssessmentSetting, Assessment, User
from app.schemas.schemas import (
    AssessmentSettingCreate, AssessmentSettingUpdate, AssessmentSettingResponse,
    AssessmentCreate, AssessmentUpdate, AssessmentResponse,
    MessageResponse
)
from datetime import datetime

router = APIRouter(prefix="/api/assessments", tags=["考核管理"])


# ==================== 考核设置 ====================

@router.get("/settings", response_model=list[AssessmentSettingResponse], summary="获取考核设置列表")
def get_settings(assessment_type: str = None, db: Session = Depends(get_db)):
    """获取考核设置列表，可按考核类型筛选"""
    query = db.query(AssessmentSetting)
    if assessment_type:
        query = query.filter(AssessmentSetting.assessment_type == assessment_type)
    return query.order_by(AssessmentSetting.created_at.desc()).all()


@router.post("/settings", response_model=AssessmentSettingResponse, summary="创建考核设置")
def create_setting(setting_data: AssessmentSettingCreate, db: Session = Depends(get_db)):
    """创建考核设置，预设开题/中期/出站考核时间和持续时间"""
    setting = AssessmentSetting(**setting_data.model_dump())
    db.add(setting)
    db.commit()
    db.refresh(setting)
    return setting


@router.put("/settings/{setting_id}", response_model=AssessmentSettingResponse, summary="更新考核设置")
def update_setting(setting_id: int, setting_data: AssessmentSettingUpdate, db: Session = Depends(get_db)):
    """更新考核设置"""
    setting = db.query(AssessmentSetting).filter(AssessmentSetting.id == setting_id).first()
    if not setting:
        raise HTTPException(status_code=404, detail="考核设置不存在")

    update_data = setting_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(setting, key, value)
    db.commit()
    db.refresh(setting)
    return setting


@router.delete("/settings/{setting_id}", response_model=MessageResponse, summary="删除考核设置")
def delete_setting(setting_id: int, db: Session = Depends(get_db)):
    """删除考核设置"""
    setting = db.query(AssessmentSetting).filter(AssessmentSetting.id == setting_id).first()
    if not setting:
        raise HTTPException(status_code=404, detail="考核设置不存在")
    db.delete(setting)
    db.commit()
    return MessageResponse(message="考核设置已删除")


# ==================== 考核记录 ====================

@router.get("/records", summary="获取考核记录列表")
def get_records(
    user_id: int = None,
    assessment_type: str = None,
    status: str = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取考核记录列表，支持按用户、类型、状态筛选"""
    query = db.query(Assessment, User.real_name).join(User, Assessment.user_id == User.id)

    if user_id:
        query = query.filter(Assessment.user_id == user_id)
    if assessment_type:
        query = query.filter(Assessment.assessment_type == assessment_type)
    if status:
        query = query.filter(Assessment.status == status)

    total = query.count()
    total_pages = (total + page_size - 1) // page_size
    results = query.order_by(Assessment.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

    items = []
    for assessment, real_name in results:
        item = AssessmentResponse.model_validate(assessment)
        item.real_name = real_name
        items.append(item.model_dump(mode="json"))

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/records/{record_id}", response_model=AssessmentResponse, summary="获取考核记录详情")
def get_record(record_id: int, db: Session = Depends(get_db)):
    """获取指定考核记录详情"""
    result = db.query(Assessment, User.real_name).join(
        User, Assessment.user_id == User.id
    ).filter(Assessment.id == record_id).first()

    if not result:
        raise HTTPException(status_code=404, detail="考核记录不存在")

    assessment, real_name = result
    response = AssessmentResponse.model_validate(assessment)
    response.real_name = real_name
    return response


@router.post("/records", response_model=AssessmentResponse, summary="提交考核资料")
def create_record(record_data: AssessmentCreate, user_id: int = Query(...), db: Session = Depends(get_db)):
    """博士后提交开题情况/中期考核/出站考核资料"""
    assessment = Assessment(
        user_id=user_id,
        assessment_type=record_data.assessment_type.value,
        title=record_data.title,
        content=record_data.content,
        submit_date=record_data.submit_date or datetime.now().date(),
        materials=record_data.materials,
        status="submitted"
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    user = db.query(User).filter(User.id == user_id).first()
    response = AssessmentResponse.model_validate(assessment)
    response.real_name = user.real_name if user else None
    return response


@router.put("/records/{record_id}", response_model=AssessmentResponse, summary="更新考核记录")
def update_record(record_id: int, record_data: AssessmentUpdate, db: Session = Depends(get_db)):
    """更新考核记录"""
    assessment = db.query(Assessment).filter(Assessment.id == record_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="考核记录不存在")

    update_data = record_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(assessment, key, value)
    db.commit()
    db.refresh(assessment)
    return assessment


@router.put("/records/{record_id}/review", response_model=AssessmentResponse, summary="评审考核记录")
def review_record(record_id: int, status: str = Query(...), score: float = None, comment: str = None, reviewer_id: int = Query(...), db: Session = Depends(get_db)):
    """管理员评审考核记录"""
    assessment = db.query(Assessment).filter(Assessment.id == record_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="考核记录不存在")

    assessment.status = status
    if score is not None:
        assessment.score = score
    if comment:
        assessment.comment = comment
    assessment.reviewer_id = reviewer_id
    assessment.review_time = datetime.now()
    db.commit()
    db.refresh(assessment)
    return assessment


@router.delete("/records/{record_id}", response_model=MessageResponse, summary="删除考核记录")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    """删除考核记录"""
    assessment = db.query(Assessment).filter(Assessment.id == record_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="考核记录不存在")
    db.delete(assessment)
    db.commit()
    return MessageResponse(message="考核记录已删除")
