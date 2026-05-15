
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database.session import get_db
from database.models import Student, User, College, Major
from schemas.schemas import (
    StudentCreate, StudentUpdate, StudentResponse,
    UserCreate, UserRole
)
from core.security import get_password_hash, require_role, get_current_active_user

router = APIRouter(prefix="/students", tags=["学生管理"])


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    db_student = db.query(Student).filter(Student.student_id == student.student_id).first()
    if db_student:
        raise HTTPException(status_code=400, detail="学号已存在")
    
    user_id = student.user_id
    if not user_id and student.username:
        hashed_password = get_password_hash(student.password or "123456")
        db_user = User(
            username=student.username,
            password_hash=hashed_password,
            role=UserRole.STUDENT
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        user_id = db_user.id
    
    db_student = Student(
        user_id=user_id,
        student_id=student.student_id,
        name=student.name,
        gender=student.gender,
        birth_date=student.birth_date,
        id_card=student.id_card,
        college_id=student.college_id,
        major_id=student.major_id,
        student_type=student.student_type,
        enrollment_date=student.enrollment_date,
        expected_graduation_date=student.expected_graduation_date,
        supervisor=student.supervisor
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.get("/", response_model=List[StudentResponse])
def get_students(
    skip: int = 0,
    limit: int = 100,
    college_id: int = None,
    major_id: int = None,
    keyword: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    query = db.query(Student)
    if college_id:
        query = query.filter(Student.college_id == college_id)
    if major_id:
        query = query.filter(Student.major_id == major_id)
    if keyword:
        query = query.filter(
            (Student.name.contains(keyword)) |
            (Student.student_id.contains(keyword))
        )
    
    students = query.offset(skip).limit(limit).all()
    return students


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN, UserRole.STUDENT]))
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    return student


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_update: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    db_student = db.query(Student).filter(Student.id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    update_data = student_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_student, key, value)
    
    db.commit()
    db.refresh(db_student)
    return db_student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_student = db.query(Student).filter(Student.id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db.delete(db_student)
    db.commit()
    return None


@router.post("/batch-import", response_model=dict)
def batch_import_students(
    students: List[StudentCreate],
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    success_count = 0
    failed_count = 0
    failed_details = []
    
    for student in students:
        try:
            db_student = db.query(Student).filter(Student.student_id == student.student_id).first()
            if db_student:
                failed_count += 1
                failed_details.append(f"学号 {student.student_id} 已存在")
                continue
            
            user_id = student.user_id
            if not user_id and student.username:
                db_user = db.query(User).filter(User.username == student.username).first()
                if db_user:
                    user_id = db_user.id
                else:
                    hashed_password = get_password_hash(student.password or "123456")
                    db_user = User(
                        username=student.username,
                        password_hash=hashed_password,
                        role=UserRole.STUDENT
                    )
                    db.add(db_user)
                    db.commit()
                    db.refresh(db_user)
                    user_id = db_user.id
            
            db_student = Student(
                user_id=user_id,
                student_id=student.student_id,
                name=student.name,
                gender=student.gender,
                college_id=student.college_id,
                major_id=student.major_id,
                student_type=student.student_type,
                supervisor=student.supervisor
            )
            db.add(db_student)
            db.commit()
            success_count += 1
        except Exception as e:
            failed_count += 1
            failed_details.append(f"学号 {student.student_id}: {str(e)}")
    
    return {
        "success": success_count,
        "failed": failed_count,
        "details": failed_details
    }


@router.post("/batch-set-graduation")
def batch_set_graduation(
    student_ids: List[int],
    graduation_date: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    from datetime import datetime
    grad_date = datetime.strptime(graduation_date, "%Y-%m-%d").date() if graduation_date else None
    
    updated_count = 0
    for student_id in student_ids:
        student = db.query(Student).filter(Student.id == student_id).first()
        if student:
            student.actual_graduation_date = grad_date
            student.is_graduated = True
            updated_count += 1
    
    db.commit()
    return {"updated": updated_count, "total": len(student_ids)}
