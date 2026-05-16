from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from ..database.database import get_db
from ..database.models import User, Student, Admin
from ..schemas.user_schemas import (
    StudentCreate, StudentResponse,
    AdminCreate, AdminResponse,
    Token
)
from ..core.security import (
    verify_password, get_password_hash,
    create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES,
    get_current_active_user
)

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": user.role,
        "user_id": user.id
    }


@router.post("/register/student", response_model=StudentResponse)
def register_student(student: StudentCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == student.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    db_student_id = db.query(Student).filter(Student.student_id == student.student_id).first()
    if db_student_id:
        raise HTTPException(status_code=400, detail="学号已存在")
    
    hashed_password = get_password_hash(student.password)
    db_user = User(username=student.username, password=hashed_password, role="student")
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    db_student = Student(
        user_id=db_user.id,
        student_id=student.student_id,
        name=student.name,
        gender=student.gender,
        birth_date=student.birth_date,
        department=student.department,
        major=student.major,
        grade=student.grade,
        class_name=student.class_name,
        phone=student.phone,
        email=student.email
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    
    return db_student


@router.post("/register/admin", response_model=AdminResponse)
def register_admin(admin: AdminCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == admin.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    hashed_password = get_password_hash(admin.password)
    db_user = User(username=admin.username, password=hashed_password, role="admin")
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    db_admin = Admin(
        user_id=db_user.id,
        name=admin.name,
        department=admin.department,
        phone=admin.phone,
        email=admin.email
    )
    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)
    
    return db_admin


@router.get("/me")
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "role": current_user.role
    }
