from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Semester
from schemas.schemas import Semester as SemesterSchema, SemesterCreate, SemesterUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/semesters")


@router.get("/", response_model=List[SemesterSchema])
def get_semesters(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semesters = db.query(Semester).order_by(Semester.year.desc()).offset(skip).limit(limit).all()
    return semesters


@router.get("/current")
def get_current_semester(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semester = db.query(Semester).filter(Semester.is_current == True, Semester.is_active == True).first()
    return semester


@router.get("/{semester_id}", response_model=SemesterSchema)
def get_semester(
    semester_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semester = db.query(Semester).filter(Semester.id == semester_id).first()
    if not semester:
        raise HTTPException(status_code=404, detail="学期不存在")
    return semester


@router.post("/", response_model=SemesterSchema)
def create_semester(
    semester_in: SemesterCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_semester = db.query(Semester).filter(Semester.code == semester_in.code).first()
    if db_semester:
        raise HTTPException(status_code=400, detail="学期编码已存在")
    
    if semester_in.is_current:
        db.query(Semester).update({Semester.is_current: False})
    
    semester = Semester(**semester_in.model_dump())
    db.add(semester)
    db.commit()
    db.refresh(semester)
    return semester


@router.put("/{semester_id}", response_model=SemesterSchema)
def update_semester(
    semester_id: int,
    semester_in: SemesterUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semester = db.query(Semester).filter(Semester.id == semester_id).first()
    if not semester:
        raise HTTPException(status_code=404, detail="学期不存在")
    
    if semester_in.is_current and not semester.is_current:
        db.query(Semester).update({Semester.is_current: False})
    
    update_data = semester_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(semester, field, value)
    
    db.commit()
    db.refresh(semester)
    return semester


@router.delete("/{semester_id}")
def delete_semester(
    semester_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semester = db.query(Semester).filter(Semester.id == semester_id).first()
    if not semester:
        raise HTTPException(status_code=404, detail="学期不存在")
    
    db.delete(semester)
    db.commit()
    return {"message": "删除成功"}


@router.patch("/{semester_id}/set-current")
def set_current_semester(
    semester_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    semester = db.query(Semester).filter(Semester.id == semester_id).first()
    if not semester:
        raise HTTPException(status_code=404, detail="学期不存在")
    
    db.query(Semester).update({Semester.is_current: False})
    semester.is_current = True
    db.commit()
    return {"message": "设置当前学期成功"}
