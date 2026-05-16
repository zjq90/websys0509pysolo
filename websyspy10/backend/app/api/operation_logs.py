
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.models import User
from app.schemas.schemas import OperationLogQuery, OperationLogResponse, PaginatedResponse, ApiResponse
from app.services.operation_log_service import OperationLogService

router = APIRouter(prefix="/operation-logs", tags=["操作日志"])

@router.get("", response_model=ApiResponse)
async def get_operation_logs(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    operator_name: Optional[str] = None,
    operation_type: Optional[str] = None,
    start_time: Optional[datetime] = None,
    end_time: Optional[datetime] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = OperationLogQuery(
        page=page,
        page_size=page_size,
        operator_name=operator_name,
        operation_type=operation_type,
        start_time=start_time,
        end_time=end_time,
        keyword=keyword
    )
    
    total, logs = OperationLogService.get_logs(db, query)
    
    return ApiResponse(
        data=PaginatedResponse(
            total=total,
            page=page,
            page_size=page_size,
            data=[OperationLogResponse.model_validate(log) for log in logs]
        )
    )

@router.get("/{log_id}", response_model=ApiResponse)
async def get_operation_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    log = OperationLogService.get_log_by_id(db, log_id)
    if not log:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="日志不存在")
    return ApiResponse(data=OperationLogResponse.model_validate(log))

@router.get("/types", response_model=ApiResponse)
async def get_operation_types(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    from sqlalchemy import distinct
    types = db.query(distinct(OperationLog.operation_type)).all()
    return ApiResponse(data=[t[0] for t in types if t[0]])
