from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
import os
import uuid

from auth import get_current_active_user, require_admin
from database import execute_query, execute_update
from config import settings

router = APIRouter()

class LeaveRequestCreate(BaseModel):
    leave_type_id: int
    start_date: str
    end_date: str
    reason: str

class ApprovalRequest(BaseModel):
    action: str
    comments: Optional[str] = None

@router.get("/types")
async def get_leave_types(
    current_user = Depends(get_current_active_user)
):
    types = execute_query(
        "SELECT * FROM leave_types WHERE is_active = 1 ORDER BY sort_order"
    )
    return types

@router.post("/request")
async def create_leave_request(
    leave_request: LeaveRequestCreate,
    current_user = Depends(get_current_active_user)
):
    leave_types = execute_query(
        "SELECT * FROM leave_types WHERE id = ?",
        (leave_request.leave_type_id,)
    )
    
    if not leave_types:
        raise HTTPException(status_code=404, detail="请假类型不存在")
    
    leave_type = leave_types[0]
    
    start_date = datetime.strptime(leave_request.start_date, "%Y-%m-%d")
    end_date = datetime.strptime(leave_request.end_date, "%Y-%m-%d")
    
    if end_date < start_date:
        raise HTTPException(status_code=400, detail="结束日期不能早于开始日期")
    
    days_count = (end_date - start_date).days + 1
    
    if leave_type["max_days"] and days_count > leave_type["max_days"]:
        raise HTTPException(
            status_code=400, 
            detail=f"该请假类型最多可申请{leave_type['max_days']}天"
        )
    
    leave_id = execute_query(
        """
        INSERT INTO leave_requests 
        (user_id, leave_type_id, start_date, end_date, days_count, reason, status)
        VALUES (?, ?, ?, ?, ?, ?, '待审批')
        """,
        (
            current_user["id"], leave_request.leave_type_id,
            leave_request.start_date, leave_request.end_date,
            days_count, leave_request.reason
        ),
        fetch=False
    )
    
    return {"message": "请假申请提交成功", "leave_id": leave_id}

@router.post("/{leave_id}/upload-attachment")
async def upload_attachment(
    leave_id: int,
    file: UploadFile = File(...),
    current_user = Depends(get_current_active_user)
):
    leave_requests = execute_query(
        "SELECT * FROM leave_requests WHERE id = ?",
        (leave_id,)
    )
    
    if not leave_requests:
        raise HTTPException(status_code=404, detail="请假申请不存在")
    
    leave = leave_requests[0]
    
    if leave["user_id"] != current_user["id"] and current_user["user_type"] != "管理员":
        raise HTTPException(status_code=403, detail="权限不足")
    
    file_ext = os.path.splitext(file.filename)[1]
    new_filename = f"leave_{leave_id}_{uuid.uuid4().hex}{file_ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, new_filename)
    
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    
    execute_update(
        "UPDATE leave_requests SET attachment_url = ? WHERE id = ?",
        (f"/uploads/{new_filename}", leave_id)
    )
    
    return {
        "message": "附件上传成功",
        "attachment_url": f"/uploads/{new_filename}"
    }

@router.get("/my-leaves")
async def get_my_leaves(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user = Depends(get_current_active_user)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["lr.user_id = ?"]
    params = [current_user["id"]]
    
    if status:
        where_clauses.append("lr.status = ?")
        params.append(status)
    if start_date:
        where_clauses.append("lr.start_date >= ?")
        params.append(start_date)
    if end_date:
        where_clauses.append("lr.end_date <= ?")
        params.append(end_date)
    
    where_sql = " AND ".join(where_clauses)
    
    leaves = execute_query(
        f"""
        SELECT lr.*, lt.name as leave_type_name, lt.color,
               u.name as user_name, u.student_id, u.user_type, u.department
        FROM leave_requests lr
        JOIN leave_types lt ON lr.leave_type_id = lt.id
        JOIN users u ON lr.user_id = u.id
        WHERE {where_sql}
        ORDER BY lr.created_at DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(*) as count
        FROM leave_requests lr
        WHERE {where_sql}
        """,
        params
    )[0]["count"]
    
    return {
        "leaves": leaves,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.get("/pending")
async def get_pending_approvals(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user = Depends(require_admin)
):
    offset = (page - 1) * page_size
    
    leaves = execute_query(
        """
        SELECT lr.*, lt.name as leave_type_name, lt.color,
               u.name as user_name, u.student_id, u.user_type, u.department
        FROM leave_requests lr
        JOIN leave_types lt ON lr.leave_type_id = lt.id
        JOIN users u ON lr.user_id = u.id
        WHERE lr.status = '待审批'
        ORDER BY lr.created_at ASC
        LIMIT ? OFFSET ?
        """,
        [page_size, offset]
    )
    
    total = execute_query(
        "SELECT COUNT(*) as count FROM leave_requests WHERE status = '待审批'"
    )[0]["count"]
    
    return {
        "leaves": leaves,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.post("/{leave_id}/approve")
async def approve_leave(
    leave_id: int,
    approval: ApprovalRequest,
    current_user = Depends(require_admin)
):
    leave_requests = execute_query(
        "SELECT * FROM leave_requests WHERE id = ?",
        (leave_id,)
    )
    
    if not leave_requests:
        raise HTTPException(status_code=404, detail="请假申请不存在")
    
    leave = leave_requests[0]
    
    if leave["status"] != "待审批":
        raise HTTPException(status_code=400, detail="该申请已处理")
    
    if approval.action not in ["已同意", "已拒绝"]:
        raise HTTPException(status_code=400, detail="无效的操作")
    
    execute_update(
        "UPDATE leave_requests SET status = ? WHERE id = ?",
        (approval.action, leave_id)
    )
    
    execute_query(
        """
        INSERT INTO approval_records (leave_id, approver_id, level, action, comments)
        VALUES (?, ?, 1, ?, ?)
        """,
        (leave_id, current_user["id"], approval.action, approval.comments),
        fetch=False
    )
    
    return {"message": f"审批成功，状态：{approval.action}"}

@router.post("/{leave_id}/cancel")
async def cancel_leave(
    leave_id: int,
    current_user = Depends(get_current_active_user)
):
    leave_requests = execute_query(
        "SELECT * FROM leave_requests WHERE id = ?",
        (leave_id,)
    )
    
    if not leave_requests:
        raise HTTPException(status_code=404, detail="请假申请不存在")
    
    leave = leave_requests[0]
    
    if leave["user_id"] != current_user["id"] and current_user["user_type"] != "管理员":
        raise HTTPException(status_code=403, detail="权限不足")
    
    if leave["status"] != "待审批":
        raise HTTPException(status_code=400, detail="只能撤销待审批的申请")
    
    execute_update(
        "UPDATE leave_requests SET status = '已销假' WHERE id = ?",
        (leave_id,)
    )
    
    return {"message": "请假申请已撤销"}

@router.delete("/{leave_id}")
async def delete_leave(
    leave_id: int,
    current_user = Depends(require_admin)
):
    leave_requests = execute_query(
        "SELECT id FROM leave_requests WHERE id = ?",
        (leave_id,)
    )
    
    if not leave_requests:
        raise HTTPException(status_code=404, detail="请假申请不存在")
    
    execute_update(
        "DELETE FROM approval_records WHERE leave_id = ?",
        (leave_id,)
    )
    
    execute_update(
        "DELETE FROM leave_requests WHERE id = ?",
        (leave_id,)
    )
    
    return {"message": "请假申请删除成功"}

@router.get("")
async def get_all_leave_requests(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user = Depends(require_admin)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["1=1"]
    params = []
    
    if status:
        where_clauses.append("lr.status = ?")
        params.append(status)
    if start_date:
        where_clauses.append("DATE(lr.created_at) >= ?")
        params.append(start_date)
    if end_date:
        where_clauses.append("DATE(lr.created_at) <= ?")
        params.append(end_date)
    
    where_sql = " AND ".join(where_clauses)
    
    leaves = execute_query(
        f"""
        SELECT lr.*, lt.name as leave_type_name, lt.color,
               u.name as user_name, u.student_id, u.user_type, u.department
        FROM leave_requests lr
        JOIN leave_types lt ON lr.leave_type_id = lt.id
        JOIN users u ON lr.user_id = u.id
        WHERE {where_sql}
        ORDER BY lr.created_at DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(*) as count
        FROM leave_requests lr
        WHERE {where_sql}
        """,
        params
    )[0]["count"]
    
    return {
        "requests": leaves,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.get("/{leave_id}/approvals")
async def get_approval_history(
    leave_id: int,
    current_user = Depends(get_current_active_user)
):
    approvals = execute_query(
        """
        SELECT ar.*, u.name as approver_name
        FROM approval_records ar
        JOIN users u ON ar.approver_id = u.id
        WHERE ar.leave_id = ?
        ORDER BY ar.approved_at ASC
        """,
        (leave_id,)
    )
    
    return approvals
