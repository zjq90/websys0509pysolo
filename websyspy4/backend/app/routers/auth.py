from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Union
from .. import schemas, models, auth, crud
from ..database import get_db

router = APIRouter(prefix="/auth", tags=["认证"])


async def get_login_data(request: Request) -> schemas.UserLogin:
    """从请求中获取登录数据，支持 form-data 和 JSON 格式"""
    content_type = request.headers.get("content-type", "")
    
    if "application/json" in content_type:
        # JSON 格式请求
        body = await request.json()
        return schemas.UserLogin(**body)
    elif "multipart/form-data" in content_type or "application/x-www-form-urlencoded" in content_type:
        # Form 格式请求
        form = await request.form()
        return schemas.UserLogin(
            username=form.get("username", ""),
            password=form.get("password", "")
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="不支持的Content-Type，请使用application/json或multipart/form-data"
        )


@router.post("/login", response_model=schemas.Token)
async def login_for_access_token(
    request: Request,
    db: Session = Depends(get_db)
):
    login_data = await get_login_data(request)
    user = auth.authenticate_user(db, login_data.username, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer", "user": user}


@router.get("/me", response_model=schemas.UserResponse)
async def read_users_me(current_user: models.User = Depends(auth.get_current_active_user)):
    return current_user
