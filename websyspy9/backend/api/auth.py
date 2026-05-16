from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from config.database import get_db
from models.models import User, RolePermission, Permission
from utils.security import create_access_token, verify_password
from schemas.schemas import Token, User as UserSchema
from config.deps import get_current_active_user

router = APIRouter()


@router.post("/login", response_model=Token)
def login(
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
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户已禁用"
        )
    if not user.allow_login:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户不允许登录"
        )
    access_token = create_access_token(subject=user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me", response_model=UserSchema)
def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    return current_user


@router.post("/impersonate/{user_id}")
def impersonate_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未授权访问"
        )
    
    if current_user.user_type != 'admin' and current_user.role_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="没有权限模拟登录"
        )
    
    target_user = db.query(User).filter(User.id == user_id).first()
    if not target_user:
        raise HTTPException(status_code=404, detail="用户不存在")
    if not target_user.is_active:
        raise HTTPException(status_code=400, detail="用户已禁用")
    if not target_user.allow_login:
        raise HTTPException(status_code=400, detail="用户不允许登录")
    
    access_token = create_access_token(subject=target_user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "impersonated_user": {
            "id": target_user.id,
            "username": target_user.username,
            "real_name": target_user.real_name
        }
    }


@router.get("/permissions")
def get_user_permissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if not current_user:
        return []
    
    if not current_user.role_id:
        return []
    
    role_perms = db.query(RolePermission).filter(RolePermission.role_id == current_user.role_id).all()
    perm_ids = [rp.permission_id for rp in role_perms]
    
    permissions = db.query(Permission).filter(Permission.id.in_(perm_ids), Permission.is_active == True).all()
    return [{"id": p.id, "name": p.name, "code": p.code, "type": p.type, "path": p.path} for p in permissions]
