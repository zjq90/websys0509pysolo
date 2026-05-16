from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Teacher, User
from schemas.schemas import Teacher as TeacherSchema, TeacherCreate, TeacherUpdate
from utils.security import get_password_hash
from config.deps import get_current_active_user

router = APIRouter(prefix="/teachers")


@router.get("/", response_model=List[TeacherSchema])
def get_teachers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teachers = db.query(Teacher).offset(skip).limit(limit).all()
    return teachers


@router.get("/{teacher_id}", response_model=TeacherSchema)
def get_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="教师不存在")
    return teacher


@router.post("/", response_model=TeacherSchema)
def create_teacher(
    teacher_in: TeacherCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_teacher = db.query(Teacher).filter(Teacher.teacher_no == teacher_in.teacher_no).first()
    if db_teacher:
        raise HTTPException(status_code=400, detail="教师工号已存在")
    
    teacher = Teacher(**teacher_in.model_dump())
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    
    if not teacher_in.user_id:
        user = User(
            username=teacher_in.teacher_no,
            password=get_password_hash("123456"),
            real_name=teacher_in.name,
            email=teacher_in.email,
            phone=teacher_in.phone,
            user_type="teacher",
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        teacher.user_id = user.id
        db.commit()
    
    return teacher


@router.put("/{teacher_id}", response_model=TeacherSchema)
def update_teacher(
    teacher_id: int,
    teacher_in: TeacherUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="教师不存在")
    
    update_data = teacher_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(teacher, field, value)
    
    db.commit()
    db.refresh(teacher)
    return teacher


@router.delete("/{teacher_id}")
def delete_teacher(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="教师不存在")
    
    db.delete(teacher)
    db.commit()
    return {"message": "删除成功"}


@router.get("/{teacher_id}/password")
def query_teacher_password(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="教师不存在")
    
    return {
        "teacher_id": teacher.id,
        "teacher_no": teacher.teacher_no,
        "name": teacher.name,
        "username": teacher.teacher_no,
        "message": "初始密码为123456，请提醒用户及时修改"
    }


@router.get("/{teacher_id}/courses")
def get_teacher_courses(
    teacher_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="教师不存在")
    
    return teacher.courses
