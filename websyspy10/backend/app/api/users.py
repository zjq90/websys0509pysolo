
from fastapi import APIRouter, Depends, HTTPException, Request, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.core.security import get_current_user, get_password_hash
from app.models.models import User
from app.schemas.schemas import UserCreate, UserUpdate, UserResponse, PaginatedResponse, ApiResponse
from app.services.operation_log_service import OperationLogService

router = APIRouter(prefix="/users", tags=["用户管理"])

@router.get("", response_model=ApiResponse)
async def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    role: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(User)
    
    if keyword:
        query = query.filter(
            User.username.contains(keyword) | 
            User.real_name.contains(keyword)
        )
    
    if role:
        query = query.filter(User.role == role)
    
    total = query.count()
    users = query.order_by(User.id.desc())\
        .offset((page - 1) * page_size)\
        .limit(page_size)\
        .all()
    
    return ApiResponse(
        data=PaginatedResponse(
            total=total,
            page=page,
            page_size=page_size,
            data=[UserResponse.model_validate(u) for u in users]
        )
    )

@router.get("/{user_id}", response_model=ApiResponse)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return ApiResponse(data=UserResponse.model_validate(user))

@router.post("", response_model=ApiResponse)
async def create_user(
    request: Request,
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing = db.query(User).filter(User.username == user_data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    password_hash = get_password_hash(user_data.password)
    user_dict = user_data.model_dump(exclude={'password'})
    user_dict['password_hash'] = password_hash
    
    db_user = User(**user_dict)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="新增",
        operation_keyword=f"新增用户: {db_user.username}({db_user.real_name})",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=UserResponse.model_validate(db_user), message="创建成功")

@router.put("/{user_id}", response_model=ApiResponse)
async def update_user(
    request: Request,
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    update_data = user_data.model_dump(exclude_unset=True)
    
    if 'password' in update_data and update_data['password']:
        update_data['password_hash'] = get_password_hash(update_data['password'])
        del update_data['password']
    
    for key, value in update_data.items():
        setattr(user, key, value)
    
    db.commit()
    db.refresh(user)
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="修改",
        operation_keyword=f"修改用户: {user.username}({user.real_name})",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=UserResponse.model_validate(user), message="更新成功")

@router.delete("/{user_id}", response_model=ApiResponse)
async def delete_user(
    request: Request,
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    if user.id == current_user.id:
        raise HTTPException(status_code=400, detail="不能删除当前登录用户")
    
    db.delete(user)
    db.commit()
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="删除",
        operation_keyword=f"删除用户: {user.username}({user.real_name})",
        ip_address=request.client.host
    )
    
    return ApiResponse(message="删除成功")
