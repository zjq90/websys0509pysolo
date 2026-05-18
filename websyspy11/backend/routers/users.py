from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from pydantic import BaseModel

from auth import get_current_active_user, require_admin
from database import execute_query, execute_update

router = APIRouter()

class UserUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    grade: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    hospital_status: Optional[str] = None
    campus: Optional[str] = None

@router.get("/")
async def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    user_type: Optional[str] = None,
    department: Optional[str] = None,
    grade: Optional[str] = None,
    campus: Optional[str] = None,
    hospital_status: Optional[str] = None,
    keyword: Optional[str] = None,
    current_user = Depends(require_admin)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["is_active = 1"]
    params = []
    
    if user_type:
        where_clauses.append("user_type = ?")
        params.append(user_type)
    if department:
        where_clauses.append("department = ?")
        params.append(department)
    if grade:
        where_clauses.append("grade = ?")
        params.append(grade)
    if campus:
        where_clauses.append("campus = ?")
        params.append(campus)
    if hospital_status:
        where_clauses.append("hospital_status = ?")
        params.append(hospital_status)
    if keyword:
        where_clauses.append("(name LIKE ? OR student_id LIKE ? OR username LIKE ?)")
        params.extend([f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"])
    
    where_sql = " AND ".join(where_clauses)
    
    users = execute_query(
        f"""
        SELECT id, username, name, student_id, user_type, department, grade, 
               phone, email, hospital_status, campus, created_at
        FROM users
        WHERE {where_sql}
        ORDER BY created_at DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"SELECT COUNT(*) as count FROM users WHERE {where_sql}",
        params
    )[0]["count"]
    
    return {
        "users": users,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.get("/{user_id}")
async def get_user(
    user_id: int,
    current_user = Depends(get_current_active_user)
):
    if current_user["user_type"] != "管理员" and current_user["id"] != user_id:
        raise HTTPException(status_code=403, detail="权限不足")
    
    users = execute_query(
        """
        SELECT id, username, name, student_id, user_type, department, grade,
               phone, email, hospital_status, campus, avatar, created_at
        FROM users
        WHERE id = ? AND is_active = 1
        """,
        (user_id,)
    )
    
    if not users:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    return users[0]

@router.put("/{user_id}")
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    current_user = Depends(get_current_active_user)
):
    if current_user["user_type"] != "管理员" and current_user["id"] != user_id:
        raise HTTPException(status_code=403, detail="权限不足")
    
    users = execute_query("SELECT id FROM users WHERE id = ?", (user_id,))
    if not users:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    update_fields = []
    params = []
    
    if user_update.name is not None:
        update_fields.append("name = ?")
        params.append(user_update.name)
    if user_update.department is not None:
        update_fields.append("department = ?")
        params.append(user_update.department)
    if user_update.grade is not None:
        update_fields.append("grade = ?")
        params.append(user_update.grade)
    if user_update.phone is not None:
        update_fields.append("phone = ?")
        params.append(user_update.phone)
    if user_update.email is not None:
        update_fields.append("email = ?")
        params.append(user_update.email)
    if user_update.hospital_status is not None and current_user["user_type"] == "管理员":
        update_fields.append("hospital_status = ?")
        params.append(user_update.hospital_status)
    if user_update.campus is not None and current_user["user_type"] == "管理员":
        update_fields.append("campus = ?")
        params.append(user_update.campus)
    
    if update_fields:
        update_fields.append("updated_at = CURRENT_TIMESTAMP")
        params.append(user_id)
        
        execute_update(
            f"UPDATE users SET {', '.join(update_fields)} WHERE id = ?",
            params
        )
    
    return {"message": "用户信息更新成功"}

@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    current_user = Depends(require_admin)
):
    if user_id == current_user["id"]:
        raise HTTPException(status_code=400, detail="不能删除自己")
    
    users = execute_query("SELECT id FROM users WHERE id = ?", (user_id,))
    if not users:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    execute_update(
        "UPDATE users SET is_active = 0 WHERE id = ?",
        (user_id,)
    )
    
    return {"message": "用户删除成功"}

@router.get("/departments/all")
async def get_departments(
    current_user = Depends(get_current_active_user)
):
    departments = execute_query(
        "SELECT id, name, parent_id, campus FROM departments WHERE is_active = 1 ORDER BY sort_order"
    )
    return departments

@router.get("/types/all")
async def get_user_types():
    return ["研究生", "博士后", "进修生", "规培生"]
