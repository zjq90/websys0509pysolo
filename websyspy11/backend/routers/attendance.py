from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from geopy.distance import geodesic

from auth import get_current_active_user, require_admin
from database import execute_query, execute_update

router = APIRouter()

class CheckinRequest(BaseModel):
    meeting_id: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    qr_token: Optional[str] = None

@router.post("/checkin")
async def checkin(
    checkin_data: CheckinRequest,
    current_user = Depends(get_current_active_user)
):
    meetings = execute_query(
        "SELECT * FROM meetings WHERE id = ? AND is_active = 1",
        (checkin_data.meeting_id,)
    )
    
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    meeting = meetings[0]
    now = datetime.now()
    
    checkin_start = datetime.fromisoformat(meeting["checkin_start"].replace('Z', '+00:00'))
    checkin_end = datetime.fromisoformat(meeting["checkin_end"].replace('Z', '+00:00'))
    start_time = datetime.fromisoformat(meeting["start_time"].replace('Z', '+00:00'))
    
    if now < checkin_start:
        raise HTTPException(status_code=400, detail="尚未到打卡时间")
    if now > checkin_end:
        raise HTTPException(status_code=400, detail="打卡时间已过")
    
    existing = execute_query(
        "SELECT * FROM attendance_records WHERE user_id = ? AND meeting_id = ?",
        (current_user["id"], checkin_data.meeting_id)
    )
    
    if existing and existing[0]["checkin_time"]:
        raise HTTPException(status_code=400, detail="您已打卡，请勿重复打卡")
    
    checkin_method = None
    qr_verified = 0
    
    if checkin_data.qr_token:
        if meeting["qr_code"] != checkin_data.qr_token:
            raise HTTPException(status_code=400, detail="二维码无效")
        
        qr_expire = datetime.fromisoformat(meeting["qr_expire_time"].replace('Z', '+00:00'))
        if now > qr_expire:
            raise HTTPException(status_code=400, detail="二维码已过期")
        
        checkin_method = "扫码"
        qr_verified = 1
    elif checkin_data.latitude and checkin_data.longitude:
        meeting_point = (meeting["latitude"], meeting["longitude"])
        user_point = (checkin_data.latitude, checkin_data.longitude)
        
        distance = geodesic(meeting_point, user_point).meters
        
        if distance > meeting["radius"]:
            raise HTTPException(
                status_code=400, 
                detail=f"超出打卡范围，请靠近会议地点打卡（当前距离: {distance:.1f}米）"
            )
        
        checkin_method = "定位"
    else:
        raise HTTPException(status_code=400, detail="请提供定位信息或扫描二维码")
    
    time_diff = (now - start_time).total_seconds() / 60
    
    if time_diff <= meeting["late_minutes"]:
        status = "正常"
    elif time_diff <= meeting["absence_minutes"]:
        status = "迟到"
    else:
        status = "缺勤"
    
    if existing:
        execute_update(
            """
            UPDATE attendance_records 
            SET checkin_time = ?, status = ?, location = ?, 
                latitude = ?, longitude = ?, checkin_method = ?, qr_verified = ?
            WHERE id = ?
            """,
            (
                now.isoformat(), status, meeting["location"],
                checkin_data.latitude, checkin_data.longitude,
                checkin_method, qr_verified, existing[0]["id"]
            )
        )
    else:
        execute_query(
            """
            INSERT INTO attendance_records 
            (user_id, meeting_id, checkin_time, status, location, 
             latitude, longitude, checkin_method, qr_verified)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                current_user["id"], checkin_data.meeting_id, now.isoformat(),
                status, meeting["location"], checkin_data.latitude,
                checkin_data.longitude, checkin_method, qr_verified
            ),
            fetch=False
        )
    
    return {
        "message": f"打卡成功，状态：{status}",
        "status": status,
        "checkin_time": now.isoformat(),
        "checkin_method": checkin_method
    }

@router.get("/my-attendance")
async def get_my_attendance(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    status: Optional[str] = None,
    current_user = Depends(get_current_active_user)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["a.user_id = ?"]
    params = [current_user["id"]]
    
    if start_date:
        where_clauses.append("DATE(m.start_time) >= ?")
        params.append(start_date)
    if end_date:
        where_clauses.append("DATE(m.start_time) <= ?")
        params.append(end_date)
    if status:
        where_clauses.append("a.status = ?")
        params.append(status)
    
    where_sql = " AND ".join(where_clauses)
    
    records = execute_query(
        f"""
        SELECT a.*, m.name as meeting_name, m.location as meeting_location,
               m.start_time, m.end_time
        FROM attendance_records a
        JOIN meetings m ON a.meeting_id = m.id
        WHERE {where_sql}
        ORDER BY m.start_time DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(*) as count 
        FROM attendance_records a
        JOIN meetings m ON a.meeting_id = m.id
        WHERE {where_sql}
        """,
        params
    )[0]["count"]
    
    return {
        "records": records,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.get("/meeting/{meeting_id}")
async def get_meeting_attendance(
    meeting_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    current_user = Depends(require_admin)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["a.meeting_id = ?"]
    params = [meeting_id]
    
    if status:
        where_clauses.append("a.status = ?")
        params.append(status)
    
    where_sql = " AND ".join(where_clauses)
    
    records = execute_query(
        f"""
        SELECT a.*, u.name, u.student_id, u.user_type, u.department
        FROM attendance_records a
        JOIN users u ON a.user_id = u.id
        WHERE {where_sql} AND u.is_active = 1
        ORDER BY a.checkin_time ASC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(*) as count 
        FROM attendance_records a
        JOIN users u ON a.user_id = u.id
        WHERE {where_sql} AND u.is_active = 1
        """,
        params
    )[0]["count"]
    
    stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM attendance_records
        WHERE meeting_id = ?
        GROUP BY status
        """,
        (meeting_id,)
    )
    
    return {
        "records": records,
        "total": total,
        "page": page,
        "page_size": page_size,
        "statistics": stats
    }

@router.put("/record/{record_id}")
async def update_attendance_record(
    record_id: int,
    status: str,
    notes: Optional[str] = None,
    current_user = Depends(require_admin)
):
    records = execute_query(
        "SELECT id FROM attendance_records WHERE id = ?",
        (record_id,)
    )
    
    if not records:
        raise HTTPException(status_code=404, detail="考勤记录不存在")
    
    execute_update(
        "UPDATE attendance_records SET status = ?, notes = ?, checkin_method = '手动' WHERE id = ?",
        (status, notes, record_id)
    )
    
    return {"message": "考勤记录更新成功"}

@router.post("/meeting/{meeting_id}/manual-checkin")
async def manual_checkin(
    meeting_id: int,
    user_id: int,
    status: str = "正常",
    current_user = Depends(require_admin)
):
    meetings = execute_query(
        "SELECT id FROM meetings WHERE id = ?",
        (meeting_id,)
    )
    
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    users = execute_query(
        "SELECT id FROM users WHERE id = ?",
        (user_id,)
    )
    
    if not users:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    existing = execute_query(
        "SELECT id FROM attendance_records WHERE meeting_id = ? AND user_id = ?",
        (meeting_id, user_id)
    )
    
    if existing:
        raise HTTPException(status_code=400, detail="该用户已有考勤记录")
    
    now = datetime.now().isoformat()
    
    execute_query(
        """
        INSERT INTO attendance_records 
        (user_id, meeting_id, checkin_time, status, checkin_method)
        VALUES (?, ?, ?, ?, '手动')
        """,
        (user_id, meeting_id, now, status),
        fetch=False
    )
    
    return {"message": "手动打卡成功"}

@router.get("/records")
async def get_attendance_records(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    meeting_id: Optional[int] = None,
    user_id: Optional[int] = None,
    status: Optional[str] = None,
    keyword: Optional[str] = None,
    current_user = Depends(get_current_active_user)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["1=1"]
    params = []
    
    if meeting_id:
        where_clauses.append("a.meeting_id = ?")
        params.append(meeting_id)
    if user_id:
        where_clauses.append("a.user_id = ?")
        params.append(user_id)
    if status:
        where_clauses.append("a.status = ?")
        params.append(status)
    if keyword:
        where_clauses.append("(u.name LIKE ? OR u.student_id LIKE ?)")
        params.extend([f"%{keyword}%", f"%{keyword}%"])
    
    if current_user["user_type"] != "管理员":
        where_clauses.append("a.user_id = ?")
        params.append(current_user["id"])
    
    where_sql = " AND ".join(where_clauses)
    
    records = execute_query(
        f"""
        SELECT a.*, u.name, u.student_id, u.department, u.user_type,
               m.name as meeting_name, m.location as meeting_location
        FROM attendance_records a
        JOIN users u ON a.user_id = u.id
        JOIN meetings m ON a.meeting_id = m.id
        WHERE {where_sql}
        ORDER BY a.checkin_time DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(*) as count
        FROM attendance_records a
        JOIN users u ON a.user_id = u.id
        WHERE {where_sql}
        """,
        params
    )[0]["count"]
    
    return {
        "records": records,
        "total": total,
        "page": page,
        "page_size": page_size
    }
