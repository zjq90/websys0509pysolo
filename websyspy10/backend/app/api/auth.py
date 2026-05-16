
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import verify_password, create_access_token, get_current_user
from app.models.models import User
from app.schemas.schemas import Token, UserResponse, ApiResponse
from app.services.operation_log_service import OperationLogService

router = APIRouter(prefix="/auth", tags=["认证"])

@router.post("/login", response_model=ApiResponse)
async def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.password_hash):
        OperationLogService.create_log(
            db=db,
            user=None,
            operation_type="登录失败",
            operation_keyword=f"用户名: {form_data.username}",
            operation_detail="用户名或密码错误",
            ip_address=request.client.host
        )
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    if not user.is_active:
        raise HTTPException(status_code=400, detail="用户已被禁用")
    
    access_token = create_access_token(data={"sub": str(user.id)})
    
    OperationLogService.create_log(
        db=db,
        user=user,
        operation_type="登录",
        operation_keyword=f"用户登录: {user.username}",
        operation_detail="登录成功",
        ip_address=request.client.host
    )
    
    return ApiResponse(
        data=Token(access_token=access_token, token_type="bearer"),
        message="登录成功"
    )

@router.get("/me", response_model=ApiResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return ApiResponse(data=UserResponse.model_validate(current_user))
