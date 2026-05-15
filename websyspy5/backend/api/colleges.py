
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database.session import get_db
from database.models import College, Major, User
from schemas.schemas import (
    CollegeCreate, CollegeResponse,
    MajorCreate, MajorResponse,
    UserRole
)
from core.security import require_role, get_current_active_user

router = APIRouter(prefix="/colleges", tags=["学院专业管理"])


@router.post("/", response_model=CollegeResponse, status_code=status.HTTP_201_CREATED)
def create_college(
    college: CollegeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    existing = db.query(College).filter(College.college_code == college.college_code).first()
    if existing:
        raise HTTPException(status_code=400, detail="学院代码已存在")
    
    db_college = College(**college.dict())
    db.add(db_college)
    db.commit()
    db.refresh(db_college)
    return db_college


@router.get("/", response_model=List[CollegeResponse])
def get_colleges(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    colleges = db.query(College).offset(skip).limit(limit).all()
    return colleges


@router.get("/{college_id}", response_model=CollegeResponse)
def get_college(
    college_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    college = db.query(College).filter(College.id == college_id).first()
    if not college:
        raise HTTPException(status_code=404, detail="学院不存在")
    return college


@router.put("/{college_id}", response_model=CollegeResponse)
def update_college(
    college_id: int,
    college_update: CollegeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_college = db.query(College).filter(College.id == college_id).first()
    if not db_college:
        raise HTTPException(status_code=404, detail="学院不存在")
    
    for key, value in college_update.dict().items():
        setattr(db_college, key, value)
    
    db.commit()
    db.refresh(db_college)
    return db_college


@router.delete("/{college_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_college(
    college_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_college = db.query(College).filter(College.id == college_id).first()
    if not db_college:
        raise HTTPException(status_code=404, detail="学院不存在")
    
    db.delete(db_college)
    db.commit()
    return None


@router.post("/{college_id}/majors", response_model=MajorResponse, status_code=status.HTTP_201_CREATED)
def create_major(
    college_id: int,
    major: MajorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    existing = db.query(Major).filter(Major.major_code == major.major_code).first()
    if existing:
        raise HTTPException(status_code=400, detail="专业代码已存在")
    
    db_major = Major(**major.dict())
    db_major.college_id = college_id
    db.add(db_major)
    db.commit()
    db.refresh(db_major)
    return db_major


@router.get("/{college_id}/majors", response_model=List[MajorResponse])
def get_college_majors(
    college_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    majors = db.query(Major).filter(Major.college_id == college_id).all()
    return majors


@router.get("/majors/{major_id}", response_model=MajorResponse)
def get_major(
    major_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    major = db.query(Major).filter(Major.id == major_id).first()
    if not major:
        raise HTTPException(status_code=404, detail="专业不存在")
    return major


@router.put("/majors/{major_id}", response_model=MajorResponse)
def update_major(
    major_id: int,
    major_update: MajorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_major = db.query(Major).filter(Major.id == major_id).first()
    if not db_major:
        raise HTTPException(status_code=404, detail="专业不存在")
    
    for key, value in major_update.dict().items():
        setattr(db_major, key, value)
    
    db.commit()
    db.refresh(db_major)
    return db_major


@router.delete("/majors/{major_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_major(
    major_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_major = db.query(Major).filter(Major.id == major_id).first()
    if not db_major:
        raise HTTPException(status_code=404, detail="专业不存在")
    
    db.delete(db_major)
    db.commit()
    return None
