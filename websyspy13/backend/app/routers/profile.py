"""
博士后进出站管理系统 - 博士后基本资料路由
处理博士后基本资料、留学经历、学习经历、工作经历、科研项目CRUD
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import PostdocProfile, StudyAbroad, Education, WorkExperience, ResearchProject
from app.schemas.schemas import (
    PostdocProfileCreate, PostdocProfileUpdate, PostdocProfileResponse,
    StudyAbroadCreate, StudyAbroadUpdate, StudyAbroadResponse,
    EducationCreate, EducationUpdate, EducationResponse,
    WorkExperienceCreate, WorkExperienceUpdate, WorkExperienceResponse,
    ResearchProjectCreate, ResearchProjectUpdate, ResearchProjectResponse,
    MessageResponse
)

router = APIRouter(prefix="/api/profile", tags=["博士后资料管理"])


# ==================== 基本资料 ====================

@router.get("/{user_id}", response_model=PostdocProfileResponse, summary="获取博士后基本资料")
def get_profile(user_id: int, db: Session = Depends(get_db)):
    """根据用户ID获取博士后基本资料"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")
    return profile


@router.post("/{user_id}", response_model=PostdocProfileResponse, summary="创建博士后基本资料")
def create_profile(user_id: int, profile_data: PostdocProfileCreate, db: Session = Depends(get_db)):
    """创建博士后基本资料"""
    existing = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="该用户已有基本资料")

    profile = PostdocProfile(user_id=user_id, **profile_data.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.put("/{user_id}", response_model=PostdocProfileResponse, summary="更新博士后基本资料")
def update_profile(user_id: int, profile_data: PostdocProfileUpdate, db: Session = Depends(get_db)):
    """更新博士后基本资料"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")

    update_data = profile_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile


# ==================== 留学经历 ====================

@router.get("/{user_id}/study-abroad", response_model=list[StudyAbroadResponse], summary="获取留学经历列表")
def get_study_abroad(user_id: int, db: Session = Depends(get_db)):
    """获取指定博士后的留学经历列表"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")
    return db.query(StudyAbroad).filter(StudyAbroad.profile_id == profile.id).all()


@router.post("/{user_id}/study-abroad", response_model=StudyAbroadResponse, summary="添加留学经历")
def create_study_abroad(user_id: int, data: StudyAbroadCreate, db: Session = Depends(get_db)):
    """添加留学经历"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")

    record = StudyAbroad(profile_id=profile.id, **data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.put("/study-abroad/{record_id}", response_model=StudyAbroadResponse, summary="更新留学经历")
def update_study_abroad(record_id: int, data: StudyAbroadUpdate, db: Session = Depends(get_db)):
    """更新留学经历"""
    record = db.query(StudyAbroad).filter(StudyAbroad.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


@router.delete("/study-abroad/{record_id}", response_model=MessageResponse, summary="删除留学经历")
def delete_study_abroad(record_id: int, db: Session = Depends(get_db)):
    """删除留学经历"""
    record = db.query(StudyAbroad).filter(StudyAbroad.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="留学经历已删除")


# ==================== 学习经历 ====================

@router.get("/{user_id}/education", response_model=list[EducationResponse], summary="获取学习经历列表")
def get_education(user_id: int, db: Session = Depends(get_db)):
    """获取指定博士后的学习经历列表"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")
    return db.query(Education).filter(Education.profile_id == profile.id).all()


@router.post("/{user_id}/education", response_model=EducationResponse, summary="添加学习经历")
def create_education(user_id: int, data: EducationCreate, db: Session = Depends(get_db)):
    """添加学习经历"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")

    record = Education(profile_id=profile.id, **data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.put("/education/{record_id}", response_model=EducationResponse, summary="更新学习经历")
def update_education(record_id: int, data: EducationUpdate, db: Session = Depends(get_db)):
    """更新学习经历"""
    record = db.query(Education).filter(Education.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


@router.delete("/education/{record_id}", response_model=MessageResponse, summary="删除学习经历")
def delete_education(record_id: int, db: Session = Depends(get_db)):
    """删除学习经历"""
    record = db.query(Education).filter(Education.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="学习经历已删除")


# ==================== 工作经历 ====================

@router.get("/{user_id}/work-experience", response_model=list[WorkExperienceResponse], summary="获取工作经历列表")
def get_work_experience(user_id: int, db: Session = Depends(get_db)):
    """获取指定博士后的工作经历列表"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")
    return db.query(WorkExperience).filter(WorkExperience.profile_id == profile.id).all()


@router.post("/{user_id}/work-experience", response_model=WorkExperienceResponse, summary="添加工作经历")
def create_work_experience(user_id: int, data: WorkExperienceCreate, db: Session = Depends(get_db)):
    """添加工作经历"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")

    record = WorkExperience(profile_id=profile.id, **data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.put("/work-experience/{record_id}", response_model=WorkExperienceResponse, summary="更新工作经历")
def update_work_experience(record_id: int, data: WorkExperienceUpdate, db: Session = Depends(get_db)):
    """更新工作经历"""
    record = db.query(WorkExperience).filter(WorkExperience.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


@router.delete("/work-experience/{record_id}", response_model=MessageResponse, summary="删除工作经历")
def delete_work_experience(record_id: int, db: Session = Depends(get_db)):
    """删除工作经历"""
    record = db.query(WorkExperience).filter(WorkExperience.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="工作经历已删除")


# ==================== 科研项目 ====================

@router.get("/{user_id}/research-projects", response_model=list[ResearchProjectResponse], summary="获取科研项目列表")
def get_research_projects(user_id: int, db: Session = Depends(get_db)):
    """获取指定博士后的科研项目列表"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")
    return db.query(ResearchProject).filter(ResearchProject.profile_id == profile.id).all()


@router.post("/{user_id}/research-projects", response_model=ResearchProjectResponse, summary="添加科研项目")
def create_research_project(user_id: int, data: ResearchProjectCreate, db: Session = Depends(get_db)):
    """添加科研项目"""
    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="博士后资料不存在")

    record = ResearchProject(profile_id=profile.id, **data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.put("/research-projects/{record_id}", response_model=ResearchProjectResponse, summary="更新科研项目")
def update_research_project(record_id: int, data: ResearchProjectUpdate, db: Session = Depends(get_db)):
    """更新科研项目"""
    record = db.query(ResearchProject).filter(ResearchProject.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record


@router.delete("/research-projects/{record_id}", response_model=MessageResponse, summary="删除科研项目")
def delete_research_project(record_id: int, db: Session = Depends(get_db)):
    """删除科研项目"""
    record = db.query(ResearchProject).filter(ResearchProject.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="科研项目已删除")
