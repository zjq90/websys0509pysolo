from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Student, User
from schemas.schemas import Student as StudentSchema, StudentCreate, StudentUpdate
from utils.security import get_password_hash
from config.deps import get_current_active_user

router = APIRouter(prefix="/students")


@router.get("/", response_model=List[StudentSchema])
def get_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    students = db.query(Student).offset(skip).limit(limit).all()
    return students


@router.get("/{student_id}", response_model=StudentSchema)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    return student


@router.post("/", response_model=StudentSchema)
def create_student(
    student_in: StudentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_student = db.query(Student).filter(Student.student_no == student_in.student_no).first()
    if db_student:
        raise HTTPException(status_code=400, detail="学号已存在")
    
    student = Student(**student_in.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    
    if not student_in.user_id:
        user = User(
            username=student_in.student_no,
            password=get_password_hash("123456"),
            real_name=student_in.name,
            email=student_in.email,
            phone=student_in.phone,
            user_type="student",
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        student.user_id = user.id
        db.commit()
    
    return student


@router.put("/{student_id}", response_model=StudentSchema)
def update_student(
    student_id: int,
    student_in: StudentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    update_data = student_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(student, field, value)
    
    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db.delete(student)
    db.commit()
    return {"message": "删除成功"}


@router.get("/{student_id}/password")
def query_student_password(
    student_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    return {
        "student_id": student.id,
        "student_no": student.student_no,
        "name": student.name,
        "username": student.student_no,
        "message": "初始密码为123456，请提醒用户及时修改"
    }
