"""
博士后进出站管理系统 - 统计分析路由
处理进出站统计、多维度分析、数据导出等
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.models import PostdocProfile, User, Application
from app.schemas.schemas import (
    PostdocDetailResponse, StatisticsResponse, StatisticsItem, MessageResponse
)
from datetime import datetime, date
import io
import json

router = APIRouter(prefix="/api/statistics", tags=["统计分析"])


@router.get("/postdoc-list", summary="获取博士后名单")
def get_postdoc_list(
    station_type: str = None,
    station_status: str = None,
    department: str = None,
    keyword: str = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取工作站/流动站博士后名单及详细信息"""
    query = db.query(PostdocProfile, User.real_name).join(
        User, PostdocProfile.user_id == User.id
    )

    if station_type:
        query = query.filter(PostdocProfile.station_type == station_type)
    if station_status:
        query = query.filter(PostdocProfile.station_status == station_status)
    if department:
        query = query.filter(PostdocProfile.department == department)
    if keyword:
        keyword_filter = f"%{keyword}%"
        query = query.filter(
            (User.real_name.like(keyword_filter)) |
            (PostdocProfile.employee_no.like(keyword_filter)) |
            (PostdocProfile.department.like(keyword_filter))
        )

    total = query.count()
    total_pages = (total + page_size - 1) // page_size
    results = query.offset((page - 1) * page_size).limit(page_size).all()

    items = []
    for profile, real_name in results:
        item = PostdocDetailResponse.model_validate(profile)
        item.real_name = real_name
        items.append(item.model_dump(mode="json"))

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/dimension-analysis", summary="多维度分析博士后人数")
def dimension_analysis(
    dimension: str = Query(..., description="分析维度: station_status/department/discipline/title_level/political_status/gender"),
    station_type: str = None,
    db: Session = Depends(get_db)
):
    """从在站状态、科室、学科、职称等级、政治面貌、性别等维度对博士后人数进行分析汇总"""
    dimension_map = {
        "station_status": PostdocProfile.station_status,
        "department": PostdocProfile.department,
        "discipline": PostdocProfile.discipline,
        "title_level": PostdocProfile.title_level,
        "political_status": PostdocProfile.political_status,
        "gender": PostdocProfile.gender,
    }

    if dimension not in dimension_map:
        raise HTTPException(status_code=400, detail="不支持的分析维度")

    column = dimension_map[dimension]
    query = db.query(column, func.count(PostdocProfile.id)).group_by(column)

    if station_type:
        query = query.filter(PostdocProfile.station_type == station_type)

    results = query.all()

    dimension_name_map = {
        "station_status": "在站状态",
        "department": "科室",
        "discipline": "学科",
        "title_level": "职称等级",
        "political_status": "政治面貌",
        "gender": "性别",
    }

    data = []
    for name, count in results:
        data.append(StatisticsItem(name=name or "未填写", value=count))

    return StatisticsResponse(
        dimension=dimension_name_map.get(dimension, dimension),
        data=data
    )


@router.get("/time-analysis", summary="按时间维度分析博士后人数")
def time_analysis(
    time_range: str = Query("3years", description="时间范围: 3years/5years/custom"),
    start_date: date = None,
    end_date: date = None,
    db: Session = Depends(get_db)
):
    """按时间（近3年、近5年、自定义时间）维度对博士后人数进行分析汇总"""
    from datetime import timedelta

    today = date.today()
    if time_range == "3years":
        start_date = today - timedelta(days=3*365)
    elif time_range == "5years":
        start_date = today - timedelta(days=5*365)
    elif time_range == "custom":
        if not start_date:
            start_date = today - timedelta(days=365)
    else:
        start_date = today - timedelta(days=3*365)

    if not end_date:
        end_date = today

    results = db.query(
        func.strftime('%Y', PostdocProfile.entry_date).label('year'),
        func.count(PostdocProfile.id)
    ).filter(
        PostdocProfile.entry_date >= start_date,
        PostdocProfile.entry_date <= end_date
    ).group_by('year').all()

    data = []
    for year, count in results:
        data.append(StatisticsItem(name=f"{year}年", value=count))

    return StatisticsResponse(
        dimension=f"进站时间分析 ({start_date} ~ {end_date})",
        data=data
    )


@router.get("/overview", summary="博士后总体统计概览")
def get_overview(db: Session = Depends(get_db)):
    """获取博士后总体统计概览数据"""
    total = db.query(PostdocProfile).count()
    in_station = db.query(PostdocProfile).filter(PostdocProfile.station_status == "in_station").count()
    out_station = db.query(PostdocProfile).filter(PostdocProfile.station_status == "out_station").count()
    not_entered = db.query(PostdocProfile).filter(PostdocProfile.station_status == "not_entered").count()
    withdrawn = db.query(PostdocProfile).filter(PostdocProfile.station_status == "withdrawn").count()

    workstation = db.query(PostdocProfile).filter(PostdocProfile.station_type == "workstation").count()
    mobile_station = db.query(PostdocProfile).filter(PostdocProfile.station_type == "mobile_station").count()

    return {
        "total": total,
        "in_station": in_station,
        "out_station": out_station,
        "not_entered": not_entered,
        "withdrawn": withdrawn,
        "workstation": workstation,
        "mobile_station": mobile_station
    }


@router.get("/export", summary="导出博士后数据")
def export_data(
    station_type: str = None,
    station_status: str = None,
    dimension: str = None,
    db: Session = Depends(get_db)
):
    """导出博士后数据为Excel文件"""
    try:
        import openpyxl
        from openpyxl.styles import Font, Alignment, PatternFill
    except ImportError:
        raise HTTPException(status_code=500, detail="请安装openpyxl: pip install openpyxl")

    if dimension:
        dimension_map = {
            "station_status": PostdocProfile.station_status,
            "department": PostdocProfile.department,
            "discipline": PostdocProfile.discipline,
            "title_level": PostdocProfile.title_level,
            "political_status": PostdocProfile.political_status,
            "gender": PostdocProfile.gender,
        }
        if dimension in dimension_map:
            column = dimension_map[dimension]
            query = db.query(column, func.count(PostdocProfile.id)).group_by(column)
            results = query.all()

            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "统计分析数据"

            headers = [dimension, "人数"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
                cell.font = Font(bold=True, color="FFFFFF")

            for row, (name, count) in enumerate(results, 2):
                ws.cell(row=row, column=1, value=name or "未填写")
                ws.cell(row=row, column=2, value=count)

            output = io.BytesIO()
            wb.save(output)
            output.seek(0)

            return StreamingResponse(
                output,
                media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                headers={"Content-Disposition": f"attachment; filename=statistics_{dimension}.xlsx"}
            )

    query = db.query(PostdocProfile, User.real_name).join(
        User, PostdocProfile.user_id == User.id
    )
    if station_type:
        query = query.filter(PostdocProfile.station_type == station_type)
    if station_status:
        query = query.filter(PostdocProfile.station_status == station_status)

    results = query.all()

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "博士后名单"

    headers = ["姓名", "工号", "科室", "站点类型", "在站状态", "性别", "学科", "职称等级", "政治面貌", "进站日期", "预计出站日期"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        cell.alignment = Alignment(horizontal="center")

    status_map = {
        "not_entered": "未进站",
        "in_station": "在站",
        "out_station": "已出站",
        "withdrawn": "已退站"
    }
    station_type_map = {
        "workstation": "工作站",
        "mobile_station": "流动站"
    }

    for row, (profile, real_name) in enumerate(results, 2):
        ws.cell(row=row, column=1, value=real_name or "")
        ws.cell(row=row, column=2, value=profile.employee_no or "")
        ws.cell(row=row, column=3, value=profile.department or "")
        ws.cell(row=row, column=4, value=station_type_map.get(profile.station_type, profile.station_type or ""))
        ws.cell(row=row, column=5, value=status_map.get(profile.station_status, profile.station_status or ""))
        ws.cell(row=row, column=6, value=profile.gender or "")
        ws.cell(row=row, column=7, value=profile.discipline or "")
        ws.cell(row=row, column=8, value=profile.title_level or "")
        ws.cell(row=row, column=9, value=profile.political_status or "")
        ws.cell(row=row, column=10, value=str(profile.entry_date) if profile.entry_date else "")
        ws.cell(row=row, column=11, value=str(profile.expected_exit_date) if profile.expected_exit_date else "")

    for col in range(1, len(headers) + 1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 15

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=postdoc_list.xlsx"}
    )
