from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from datetime import datetime, timedelta
import pandas as pd
from io import BytesIO
from fastapi.responses import StreamingResponse

from auth import get_current_active_user, require_admin
from database import execute_query

router = APIRouter()

@router.get("/summary")
async def get_statistics_summary(
    current_user = Depends(get_current_active_user)
):
    total_users = execute_query(
        "SELECT COUNT(*) as count FROM users WHERE is_active = 1"
    )[0]["count"]
    
    total_meetings = execute_query(
        "SELECT COUNT(*) as count FROM meetings WHERE is_active = 1"
    )[0]["count"]
    
    attendance_stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM attendance_records
        GROUP BY status
        """
    )
    
    leave_stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM leave_requests
        GROUP BY status
        """
    )
    
    return {
        "total_users": total_users,
        "total_meetings": total_meetings,
        "attendance_statistics": attendance_stats,
        "leave_statistics": leave_stats
    }

@router.get("/my")
async def get_my_statistics(
    current_user = Depends(get_current_active_user)
):
    attendance_stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM attendance_records
        WHERE user_id = ?
        GROUP BY status
        """,
        (current_user["id"],)
    )
    
    result = {
        "正常": 0,
        "迟到": 0,
        "缺勤": 0,
        "请假": 0
    }
    
    for stat in attendance_stats:
        if stat["status"] in result:
            result[stat["status"]] = stat["count"]
    
    return result

@router.get("/overview")
async def get_overview_statistics(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user = Depends(require_admin)
):
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    total_users = execute_query(
        "SELECT COUNT(*) as count FROM users WHERE is_active = 1 AND user_type != '管理员'"
    )[0]["count"]
    
    total_meetings = execute_query(
        """
        SELECT COUNT(*) as count 
        FROM meetings 
        WHERE is_active = 1 
        AND DATE(start_time) >= ? 
        AND DATE(start_time) <= ?
        """,
        (start_date, end_date)
    )[0]["count"]
    
    attendance_stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM attendance_records a
        JOIN meetings m ON a.meeting_id = m.id
        WHERE DATE(m.start_time) >= ? AND DATE(m.start_time) <= ?
        GROUP BY status
        """,
        (start_date, end_date)
    )
    
    leave_stats = execute_query(
        """
        SELECT status, COUNT(*) as count
        FROM leave_requests
        WHERE created_at >= ? AND created_at <= ?
        GROUP BY status
        """,
        (start_date + " 00:00:00", end_date + " 23:59:59")
    )
    
    return {
        "total_users": total_users,
        "total_meetings": total_meetings,
        "attendance_statistics": attendance_stats,
        "leave_statistics": leave_stats,
        "period": {"start_date": start_date, "end_date": end_date}
    }

@router.get("/user-attendance")
async def get_user_attendance_statistics(
    user_type: Optional[str] = None,
    department: Optional[str] = None,
    grade: Optional[str] = None,
    campus: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    keyword: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user = Depends(require_admin)
):
    offset = (page - 1) * page_size
    
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    user_where = ["u.is_active = 1", "u.user_type != '管理员'"]
    user_params = []
    
    if user_type:
        user_where.append("u.user_type = ?")
        user_params.append(user_type)
    if department:
        user_where.append("u.department = ?")
        user_params.append(department)
    if grade:
        user_where.append("u.grade = ?")
        user_params.append(grade)
    if campus:
        user_where.append("u.campus = ?")
        user_params.append(campus)
    if keyword:
        user_where.append("(u.name LIKE ? OR u.student_id LIKE ?)")
        user_params.extend([f"%{keyword}%", f"%{keyword}%"])
    
    user_where_sql = " AND ".join(user_where)
    
    users = execute_query(
        f"""
        SELECT u.id, u.name, u.student_id, u.user_type, u.department, 
               u.grade, u.campus, u.hospital_status,
               COUNT(DISTINCT a.meeting_id) as total_meetings,
               SUM(CASE WHEN a.status = '正常' THEN 1 ELSE 0 END) as normal_count,
               SUM(CASE WHEN a.status = '迟到' THEN 1 ELSE 0 END) as late_count,
               SUM(CASE WHEN a.status = '早退' THEN 1 ELSE 0 END) as early_leave_count,
               SUM(CASE WHEN a.status = '缺勤' THEN 1 ELSE 0 END) as absence_count,
               SUM(CASE WHEN a.status = '请假' THEN 1 ELSE 0 END) as leave_count
        FROM users u
        LEFT JOIN attendance_records a ON u.id = a.user_id
        LEFT JOIN meetings m ON a.meeting_id = m.id
        WHERE {user_where_sql}
        AND (m.id IS NULL OR (DATE(m.start_time) >= ? AND DATE(m.start_time) <= ?))
        GROUP BY u.id
        ORDER BY total_meetings DESC, u.name ASC
        LIMIT ? OFFSET ?
        """,
        user_params + [start_date, end_date, page_size, offset]
    )
    
    total = execute_query(
        f"""
        SELECT COUNT(DISTINCT u.id) as count
        FROM users u
        WHERE {user_where_sql}
        """,
        user_params
    )[0]["count"]
    
    for user in users:
        if user["total_meetings"] > 0:
            user["attendance_rate"] = round(
                (user["normal_count"] + user["leave_count"]) / user["total_meetings"] * 100, 
                2
            )
        else:
            user["attendance_rate"] = 0
    
    return {
        "users": users,
        "total": total,
        "page": page,
        "page_size": page_size,
        "period": {"start_date": start_date, "end_date": end_date}
    }

@router.get("/duty-statistics/{user_id}")
async def get_user_duty_statistics(
    user_id: int,
    year: Optional[int] = None,
    month: Optional[int] = None,
    current_user = Depends(get_current_active_user)
):
    if current_user["user_type"] != "管理员" and current_user["id"] != user_id:
        raise HTTPException(status_code=403, detail="权限不足")
    
    if not year:
        year = datetime.now().year
    if not month:
        month = datetime.now().month
    
    duty_stats = execute_query(
        """
        SELECT 
            COUNT(*) as total_days,
            SUM(CASE WHEN duty_type = '白班' THEN 1 ELSE 0 END) as day_shift,
            SUM(CASE WHEN duty_type = '夜班' THEN 1 ELSE 0 END) as night_shift
        FROM duty_schedules
        WHERE user_id = ? AND strftime('%Y', duty_date) = ? AND strftime('%m', duty_date) = ?
        """,
        (user_id, str(year), f"{month:02d}")
    )
    
    violation_stats = execute_query(
        """
        SELECT violation_type, COUNT(*) as count
        FROM violation_records
        WHERE user_id = ? AND strftime('%Y', violation_date) = ? AND strftime('%m', violation_date) = ?
        GROUP BY violation_type
        """,
        (user_id, str(year), f"{month:02d}")
    )
    
    return {
        "duty_statistics": duty_stats[0],
        "violation_statistics": violation_stats,
        "year": year,
        "month": month
    }

@router.get("/export/attendance")
async def export_attendance(
    user_type: Optional[str] = None,
    department: Optional[str] = None,
    grade: Optional[str] = None,
    campus: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    export_type: str = Query("excel", description="excel or csv"),
    current_user = Depends(require_admin)
):
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    where_clauses = ["u.is_active = 1", "u.user_type != '管理员'"]
    params = []
    
    if user_type:
        where_clauses.append("u.user_type = ?")
        params.append(user_type)
    if department:
        where_clauses.append("u.department = ?")
        params.append(department)
    if grade:
        where_clauses.append("u.grade = ?")
        params.append(grade)
    if campus:
        where_clauses.append("u.campus = ?")
        params.append(campus)
    
    where_sql = " AND ".join(where_clauses)
    
    data = execute_query(
        f"""
        SELECT u.name as 姓名, u.student_id as 学号, u.user_type as 类型,
               u.department as 科室, u.grade as 年级, u.campus as 院区,
               COUNT(DISTINCT a.meeting_id) as 会议总数,
               SUM(CASE WHEN a.status = '正常' THEN 1 ELSE 0 END) as 正常次数,
               SUM(CASE WHEN a.status = '迟到' THEN 1 ELSE 0 END) as 迟到次数,
               SUM(CASE WHEN a.status = '早退' THEN 1 ELSE 0 END) as 早退次数,
               SUM(CASE WHEN a.status = '缺勤' THEN 1 ELSE 0 END) as 缺勤次数,
               SUM(CASE WHEN a.status = '请假' THEN 1 ELSE 0 END) as 请假次数
        FROM users u
        LEFT JOIN attendance_records a ON u.id = a.user_id
        LEFT JOIN meetings m ON a.meeting_id = m.id
        WHERE {where_sql}
        AND (m.id IS NULL OR (DATE(m.start_time) >= ? AND DATE(m.start_time) <= ?))
        GROUP BY u.id
        ORDER BY u.name ASC
        """,
        params + [start_date, end_date]
    )
    
    df = pd.DataFrame(data)
    
    output = BytesIO()
    if export_type == "excel":
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="考勤统计")
        output.seek(0)
        media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        filename = f"attendance_statistics_{start_date}_{end_date}.xlsx"
    else:
        df.to_csv(output, index=False, encoding="utf-8-sig")
        output.seek(0)
        media_type = "text/csv"
        filename = f"attendance_statistics_{start_date}_{end_date}.csv"
    
    return StreamingResponse(
        output,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@router.get("/export/leave")
async def export_leave_records(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    status: Optional[str] = None,
    export_type: str = Query("excel", description="excel or csv"),
    current_user = Depends(require_admin)
):
    if not start_date:
        start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    where_clauses = ["DATE(lr.created_at) >= ?", "DATE(lr.created_at) <= ?"]
    params = [start_date, end_date]
    
    if status:
        where_clauses.append("lr.status = ?")
        params.append(status)
    
    where_sql = " AND ".join(where_clauses)
    
    data = execute_query(
        f"""
        SELECT u.name as 姓名, u.student_id as 学号, u.user_type as 类型,
               u.department as 科室, lt.name as 请假类型, lr.start_date as 开始日期,
               lr.end_date as 结束日期, lr.days_count as 天数, lr.reason as 原因,
               lr.status as 状态, lr.created_at as 申请时间
        FROM leave_requests lr
        JOIN leave_types lt ON lr.leave_type_id = lt.id
        JOIN users u ON lr.user_id = u.id
        WHERE {where_sql}
        ORDER BY lr.created_at DESC
        """,
        params
    )
    
    df = pd.DataFrame(data)
    
    output = BytesIO()
    if export_type == "excel":
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="请假记录")
        output.seek(0)
        media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        filename = f"leave_records_{start_date}_{end_date}.xlsx"
    else:
        df.to_csv(output, index=False, encoding="utf-8-sig")
        output.seek(0)
        media_type = "text/csv"
        filename = f"leave_records_{start_date}_{end_date}.csv"
    
    return StreamingResponse(
        output,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@router.get("/monthly-summary")
async def get_monthly_summary(
    year: Optional[int] = None,
    current_user = Depends(require_admin)
):
    if not year:
        year = datetime.now().year
    
    monthly_data = []
    
    for month in range(1, 13):
        month_str = f"{month:02d}"
        
        meeting_count = execute_query(
            """
            SELECT COUNT(*) as count
            FROM meetings
            WHERE strftime('%Y', start_time) = ? AND strftime('%m', start_time) = ?
            """,
            (str(year), month_str)
        )[0]["count"]
        
        attendance_stats = execute_query(
            """
            SELECT status, COUNT(*) as count
            FROM attendance_records a
            JOIN meetings m ON a.meeting_id = m.id
            WHERE strftime('%Y', m.start_time) = ? AND strftime('%m', m.start_time) = ?
            GROUP BY status
            """,
            (str(year), month_str)
        )
        
        leave_count = execute_query(
            """
            SELECT COUNT(*) as count
            FROM leave_requests
            WHERE strftime('%Y', created_at) = ? AND strftime('%m', created_at) = ?
            """,
            (str(year), month_str)
        )[0]["count"]
        
        monthly_data.append({
            "month": month,
            "meeting_count": meeting_count,
            "attendance_statistics": attendance_stats,
            "leave_count": leave_count
        })
    
    return {
        "year": year,
        "monthly_data": monthly_data
    }
