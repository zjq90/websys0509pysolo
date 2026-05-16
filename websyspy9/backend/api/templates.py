from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import SystemTemplate
from schemas.schemas import SystemTemplate as TemplateSchema, SystemTemplateCreate, SystemTemplateUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/templates")


@router.get("/", response_model=List[TemplateSchema])
def get_templates(
    skip: int = 0,
    limit: int = 100,
    type: str = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    query = db.query(SystemTemplate)
    if type:
        query = query.filter(SystemTemplate.type == type)
    
    templates = query.offset(skip).limit(limit).all()
    return templates


@router.get("/{template_id}", response_model=TemplateSchema)
def get_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    template = db.query(SystemTemplate).filter(SystemTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    return template


@router.post("/", response_model=TemplateSchema)
def create_template(
    template_in: SystemTemplateCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_template = db.query(SystemTemplate).filter(SystemTemplate.code == template_in.code).first()
    if db_template:
        raise HTTPException(status_code=400, detail="模板编码已存在")
    
    template = SystemTemplate(**template_in.model_dump())
    db.add(template)
    db.commit()
    db.refresh(template)
    return template


@router.put("/{template_id}", response_model=TemplateSchema)
def update_template(
    template_id: int,
    template_in: SystemTemplateUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    template = db.query(SystemTemplate).filter(SystemTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    
    update_data = template_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(template, field, value)
    
    db.commit()
    db.refresh(template)
    return template


@router.delete("/{template_id}")
def delete_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    template = db.query(SystemTemplate).filter(SystemTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    
    db.delete(template)
    db.commit()
    return {"message": "删除成功"}
