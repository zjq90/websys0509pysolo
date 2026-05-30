"""
博士后进出站管理系统 - 用户认证路由
处理用户注册、登录等认证相关接口
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import User, PostdocProfile
from app.schemas.schemas import UserCreate, UserLogin, UserResponse, TokenResponse, MessageResponse
import hashlib
import secrets

router = APIRouter(prefix="/api/auth", tags=["认证管理"])


def hash_password(password: str) -> str:
    """对密码进行哈希加密"""
    return hashlib.sha256(password.encode()).hexdigest()


def generate_token(user_id: int) -> str:
    """生成简单的访问令牌"""
    return secrets.token_hex(32) + str(user_id)


@router.post("/register", response_model=TokenResponse, summary="用户注册")
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """注册新用户，如果是博士后角色则自动创建基本资料记录"""
    existing = db.query(User).filter(User.username == user_data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")

    user = User(
        username=user_data.username,
        password_hash=hash_password(user_data.password),
        real_name=user_data.real_name,
        role=user_data.role.value,
        phone=user_data.phone,
        email=user_data.email
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    if user.role == "postdoc":
        profile = PostdocProfile(user_id=user.id)
        db.add(profile)
        db.commit()

    token = generate_token(user.id)
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user)
    )


@router.post("/login", response_model=TokenResponse, summary="用户登录")
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    """用户登录，验证用户名和密码"""
    user = db.query(User).filter(User.username == login_data.username).first()
    if not user or user.password_hash != hash_password(login_data.password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="用户已被禁用")

    token = generate_token(user.id)
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user)
    )


@router.get("/users", response_model=list[UserResponse], summary="获取用户列表")
def get_users(role: str = None, db: Session = Depends(get_db)):
    """获取用户列表，可按角色筛选"""
    query = db.query(User)
    if role:
        query = query.filter(User.role == role)
    return query.all()


@router.get("/users/{user_id}", response_model=UserResponse, summary="获取用户详情")
def get_user(user_id: int, db: Session = Depends(get_db)):
    """根据ID获取用户详情"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user


@router.put("/users/{user_id}", response_model=UserResponse, summary="更新用户信息")
def update_user(user_id: int, user_data: dict, db: Session = Depends(get_db)):
    """更新用户基本信息"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    for key, value in user_data.items():
        if value is not None and hasattr(user, key):
            setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user


@router.delete("/users/{user_id}", response_model=MessageResponse, summary="删除用户")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """删除用户"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    db.delete(user)
    db.commit()
    return MessageResponse(message="用户已删除")
