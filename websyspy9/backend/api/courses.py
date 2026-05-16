from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Course
from schemas.schemas import Course as CourseSchema, CourseCreate, CourseUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/courses")


@router.get("/", response_model=List[CourseSchema])
def get_courses(
    skip: int = 0,
    limit: int = 100,
    semester_id: int = None,
    teacher_id: int = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    query = db.query(Course)
    if semester_id:
        query = query.filter(Course.semester_id == semester_id)
    if teacher_id:
        query = query.filter(Course.teacher_id == teacher_id)
    
    courses = query.offset(skip).limit(limit).all()
    return courses


@router.get("/{course_id}", response_model=CourseSchema)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    return course


@router.post("/", response_model=CourseSchema)
def create_course(
    course_in: CourseCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_course = db.query(Course).filter(Course.course_code == course_in.course_code).first()
    if db_course:
        raise HTTPException(status_code=400, detail="课程编码已存在")
    
    course = Course(**course_in.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.put("/{course_id}", response_model=CourseSchema)
def update_course(
    course_id: int,
    course_in: CourseUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    
    update_data = course_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(course, field, value)
    
    db.commit()
    db.refresh(course)
    return course


@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    
    db.delete(course)
    db.commit()
    return {"message": "删除成功"}
