from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Classroom
from schemas.schemas import Classroom as ClassroomSchema, ClassroomCreate, ClassroomUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/classrooms")


@router.get("/", response_model=List[ClassroomSchema])
def get_classrooms(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    classrooms = db.query(Classroom).offset(skip).limit(limit).all()
    return classrooms


@router.get("/{classroom_id}", response_model=ClassroomSchema)
def get_classroom(
    classroom_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    classroom = db.query(Classroom).filter(Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="教室不存在")
    return classroom


@router.post("/", response_model=ClassroomSchema)
def create_classroom(
    classroom_in: ClassroomCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_classroom = db.query(Classroom).filter(Classroom.code == classroom_in.code).first()
    if db_classroom:
        raise HTTPException(status_code=400, detail="教室编码已存在")
    
    classroom = Classroom(**classroom_in.model_dump())
    db.add(classroom)
    db.commit()
    db.refresh(classroom)
    return classroom


@router.put("/{classroom_id}", response_model=ClassroomSchema)
def update_classroom(
    classroom_id: int,
    classroom_in: ClassroomUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    classroom = db.query(Classroom).filter(Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="教室不存在")
    
    update_data = classroom_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(classroom, field, value)
    
    db.commit()
    db.refresh(classroom)
    return classroom


@router.delete("/{classroom_id}")
def delete_classroom(
    classroom_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    classroom = db.query(Classroom).filter(Classroom.id == classroom_id).first()
    if not classroom:
        raise HTTPException(status_code=404, detail="教室不存在")
    
    db.delete(classroom)
    db.commit()
    return {"message": "删除成功"}
