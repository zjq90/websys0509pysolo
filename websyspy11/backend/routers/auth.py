from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from pydantic import BaseModel
from typing import Optional

from auth import create_access_token, get_current_active_user
from database import execute_query
from config import settings

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict

class UserRegister(BaseModel):
    username: str
    password: str
    name: str
    student_id: str
    user_type: str
    department: Optional[str] = None
    grade: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None

def verify_password(plain_password: str, hashed_password: str) -> bool:
    import hashlib
    password_hash = hashlib.sha256(plain_password.encode()).hexdigest()
    return password_hash == hashed_password

@router.post("/login", response_model=LoginResponse)
async def login(
    username: str = Form(...),
    password: str = Form(...)
):
    print(f"登录尝试: username={username}")
    
    users = execute_query(
        "SELECT * FROM users WHERE username = ? AND is_active = 1",
        (username,)
    )
    
    print(f"查询到用户: {len(users) if users else 0}个")
    
    if not users:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = users[0]
    
    if not verify_password(password, user["password"]):
        print(f"密码验证失败")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    print(f"密码验证成功, 生成token")
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={
            "sub": user["username"],
            "user_id": user["id"],
            "user_type": user["user_type"]
        },
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "name": user["name"],
            "student_id": user["student_id"],
            "user_type": user["user_type"],
            "department": user["department"],
            "grade": user["grade"],
            "hospital_status": user["hospital_status"],
            "campus": user["campus"],
            "phone": user["phone"],
            "email": user["email"]
        }
    }

@router.post("/login/json", response_model=LoginResponse)
async def login_json(request: LoginRequest):
    print(f"JSON登录尝试: username={request.username}")
    
    users = execute_query(
        "SELECT * FROM users WHERE username = ? AND is_active = 1",
        (request.username,)
    )
    
    if not users:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = users[0]
    
    if not verify_password(request.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={
            "sub": user["username"],
            "user_id": user["id"],
            "user_type": user["user_type"]
        },
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "username": user["username"],
            "name": user["name"],
            "student_id": user["student_id"],
            "user_type": user["user_type"],
            "department": user["department"],
            "grade": user["grade"],
            "hospital_status": user["hospital_status"],
            "campus": user["campus"],
            "phone": user["phone"],
            "email": user["email"]
        }
    }

@router.get("/me")
async def read_users_me(current_user = Depends(get_current_active_user)):
    return {
        "id": current_user["id"],
        "username": current_user["username"],
        "name": current_user["name"],
        "student_id": current_user["student_id"],
        "user_type": current_user["user_type"],
        "department": current_user["department"],
        "grade": current_user["grade"],
        "phone": current_user["phone"],
        "email": current_user["email"],
        "hospital_status": current_user["hospital_status"],
        "campus": current_user["campus"],
        "created_at": current_user["created_at"]
    }

@router.post("/change-password")
async def change_password(
    old_password: str,
    new_password: str,
    current_user = Depends(get_current_active_user)
):
    import hashlib
    old_password_hash = hashlib.sha256(old_password.encode()).hexdigest()
    
    if current_user["password"] != old_password_hash:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="原密码错误"
        )
    
    new_password_hash = hashlib.sha256(new_password.encode()).hexdigest()
    
    execute_query(
        "UPDATE users SET password = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
        (new_password_hash, current_user["id"]),
        fetch=False
    )
    
    return {"message": "密码修改成功"}
