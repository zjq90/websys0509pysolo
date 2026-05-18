from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
import uuid
import qrcode
import os

from auth import get_current_active_user, require_admin
from database import execute_query, execute_update
from config import settings

router = APIRouter()

class MeetingCreate(BaseModel):
    name: str
    description: Optional[str] = None
    location: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius: int = 100
    start_time: str
    end_time: str
    checkin_start: str
    checkin_end: str
    late_minutes: int = 15
    absence_minutes: int = 30

class MeetingUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radius: Optional[int] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    checkin_start: Optional[str] = None
    checkin_end: Optional[str] = None
    late_minutes: Optional[int] = None
    absence_minutes: Optional[int] = None

@router.get("")
async def get_meetings(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    keyword: Optional[str] = None,
    current_user = Depends(get_current_active_user)
):
    offset = (page - 1) * page_size
    
    where_clauses = ["is_active = 1"]
    params = []
    
    if start_date:
        where_clauses.append("DATE(start_time) >= ?")
        params.append(start_date)
    if end_date:
        where_clauses.append("DATE(start_time) <= ?")
        params.append(end_date)
    if keyword:
        where_clauses.append("(name LIKE ? OR location LIKE ?)")
        params.extend([f"%{keyword}%", f"%{keyword}%"])
    
    where_sql = " AND ".join(where_clauses)
    
    meetings = execute_query(
        f"""
        SELECT m.*, u.name as creator_name
        FROM meetings m
        LEFT JOIN users u ON m.created_by = u.id
        WHERE {where_sql}
        ORDER BY m.start_time DESC
        LIMIT ? OFFSET ?
        """,
        params + [page_size, offset]
    )
    
    total = execute_query(
        f"SELECT COUNT(*) as count FROM meetings WHERE {where_sql}",
        params
    )[0]["count"]
    
    return {
        "meetings": meetings,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@router.get("/today")
async def get_today_meetings(
    current_user = Depends(get_current_active_user)
):
    today = datetime.now().strftime("%Y-%m-%d")
    
    meetings = execute_query(
        """
        SELECT m.*, 
               CASE WHEN a.id IS NOT NULL THEN 1 ELSE 0 END as has_checked_in,
               a.status as checkin_status,
               a.checkin_time
        FROM meetings m
        LEFT JOIN attendance_records a ON m.id = a.meeting_id AND a.user_id = ?
        WHERE DATE(m.start_time) = ? AND m.is_active = 1
        ORDER BY m.start_time ASC
        """,
        (current_user["id"], today)
    )
    
    return meetings

@router.get("/{meeting_id}")
async def get_meeting(
    meeting_id: int,
    current_user = Depends(get_current_active_user)
):
    meetings = execute_query(
        """
        SELECT m.*, u.name as creator_name
        FROM meetings m
        LEFT JOIN users u ON m.created_by = u.id
        WHERE m.id = ? AND m.is_active = 1
        """,
        (meeting_id,)
    )
    
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    return meetings[0]

@router.post("")
async def create_meeting(
    meeting: MeetingCreate,
    current_user = Depends(require_admin)
):
    meeting_id = execute_query(
        """
        INSERT INTO meetings (
            name, description, location, latitude, longitude, radius,
            start_time, end_time, checkin_start, checkin_end,
            late_minutes, absence_minutes, created_by
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            meeting.name, meeting.description, meeting.location,
            meeting.latitude, meeting.longitude, meeting.radius,
            meeting.start_time, meeting.end_time,
            meeting.checkin_start, meeting.checkin_end,
            meeting.late_minutes, meeting.absence_minutes,
            current_user["id"]
        ),
        fetch=False
    )
    
    return {"message": "会议创建成功", "meeting_id": meeting_id}

@router.put("/{meeting_id}")
async def update_meeting(
    meeting_id: int,
    meeting_update: MeetingUpdate,
    current_user = Depends(require_admin)
):
    meetings = execute_query("SELECT id FROM meetings WHERE id = ?", (meeting_id,))
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    update_fields = []
    params = []
    
    for field, value in meeting_update.dict(exclude_unset=True).items():
        update_fields.append(f"{field} = ?")
        params.append(value)
    
    if update_fields:
        params.append(meeting_id)
        execute_update(
            f"UPDATE meetings SET {', '.join(update_fields)} WHERE id = ?",
            params
        )
    
    return {"message": "会议更新成功"}

@router.delete("/{meeting_id}")
async def delete_meeting(
    meeting_id: int,
    current_user = Depends(require_admin)
):
    meetings = execute_query("SELECT id FROM meetings WHERE id = ?", (meeting_id,))
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    execute_update(
        "UPDATE meetings SET is_active = 0 WHERE id = ?",
        (meeting_id,)
    )
    
    return {"message": "会议删除成功"}

@router.post("/{meeting_id}/generate-qr")
async def generate_qr_code(
    meeting_id: int,
    current_user = Depends(require_admin)
):
    meetings = execute_query("SELECT id, name FROM meetings WHERE id = ?", (meeting_id,))
    if not meetings:
        raise HTTPException(status_code=404, detail="会议不存在")
    
    qr_token = str(uuid.uuid4())
    qr_expire = (datetime.now() + timedelta(hours=1)).isoformat()
    
    execute_update(
        "UPDATE meetings SET qr_code = ?, qr_expire_time = ? WHERE id = ?",
        (qr_token, qr_expire, meeting_id)
    )
    
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(f"meeting:{meeting_id}:{qr_token}")
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    qr_path = os.path.join(settings.UPLOAD_DIR, f"qr_meeting_{meeting_id}.png")
    img.save(qr_path)
    
    return {
        "message": "二维码生成成功",
        "qr_url": f"/uploads/qr_meeting_{meeting_id}.png",
        "qr_token": qr_token,
        "expire_time": qr_expire
    }

from datetime import timedelta
