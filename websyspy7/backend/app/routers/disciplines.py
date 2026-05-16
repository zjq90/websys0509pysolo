from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/disciplines", tags=["学科管理"])


@router.get("/", response_model=List[schemas.DisciplineResponse])
def get_disciplines(
    type: Optional[str] = None,
    is_key: Optional[bool] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    query = db.query(models.Discipline)
    if type:
        query = query.filter(models.Discipline.type == type)
    if is_key is not None:
        query = query.filter(models.Discipline.is_key == is_key)
    disciplines = query.offset(skip).limit(limit).all()
    return disciplines


@router.get("/{discipline_id}", response_model=schemas.DisciplineResponse)
def get_discipline(
    discipline_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    discipline = db.query(models.Discipline).filter(models.Discipline.id == discipline_id).first()
    if not discipline:
        raise HTTPException(status_code=404, detail="学科不存在")
    return discipline


@router.post("/", response_model=schemas.DisciplineResponse)
def create_discipline(
    discipline: schemas.DisciplineCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.require_role("admin"))
):
    existing = db.query(models.Discipline).filter(models.Discipline.code == discipline.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="学科代码已存在")
    db_discipline = models.Discipline(**discipline.dict())
    db.add(db_discipline)
    db.commit()
    db.refresh(db_discipline)
    return db_discipline


@router.put("/{discipline_id}", response_model=schemas.DisciplineResponse)
def update_discipline(
    discipline_id: int,
    discipline_update: schemas.DisciplineUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.require_role("admin"))
):
    db_discipline = db.query(models.Discipline).filter(models.Discipline.id == discipline_id).first()
    if not db_discipline:
        raise HTTPException(status_code=404, detail="学科不存在")
    
    update_data = discipline_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_discipline, field, value)
    
    db.commit()
    db.refresh(db_discipline)
    return db_discipline


@router.delete("/{discipline_id}")
def delete_discipline(
    discipline_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.require_role("admin"))
):
    db_discipline = db.query(models.Discipline).filter(models.Discipline.id == discipline_id).first()
    if not db_discipline:
        raise HTTPException(status_code=404, detail="学科不存在")
    db.delete(db_discipline)
    db.commit()
    return {"message": "删除成功"}
