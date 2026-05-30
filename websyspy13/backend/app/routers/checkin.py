"""
博士后进出站管理系统 - 报到管理路由
处理报到记录、报到须知、二维码报到等
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Checkin, CheckinNotice, User, PostdocProfile
from app.schemas.schemas import (
    CheckinCreate, CheckinResponse, BatchCheckinRequest, BatchDeleteRequest,
    CheckinNoticeCreate, CheckinNoticeUpdate, CheckinNoticeResponse,
    MessageResponse
)
from datetime import datetime

router = APIRouter(prefix="/api/checkin", tags=["报到管理"])


# ==================== 报到记录 ====================

@router.get("/records", summary="获取报到记录列表")
def get_checkin_records(
    department: str = None,
    keyword: str = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取报到记录列表，支持按科室、关键词筛选和分页"""
    query = db.query(Checkin)

    if department:
        query = query.filter(Checkin.department == department)
    if keyword:
        keyword_filter = f"%{keyword}%"
        query = query.filter(
            (Checkin.real_name.like(keyword_filter)) |
            (Checkin.employee_no.like(keyword_filter)) |
            (Checkin.department.like(keyword_filter))
        )

    total = query.count()
    total_pages = (total + page_size - 1) // page_size
    records = query.order_by(Checkin.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

    items = [CheckinResponse.model_validate(r).model_dump(mode="json") for r in records]

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/department-summary", summary="按科室查看报到情况")
def get_department_checkin_summary(db: Session = Depends(get_db)):
    """按科室维度统计报到情况"""
    from sqlalchemy import func
    results = db.query(
        Checkin.department,
        func.count(Checkin.id).label("checkin_count")
    ).filter(Checkin.status == "checked_in").group_by(Checkin.department).all()

    total_postdocs = db.query(PostdocProfile).filter(
        PostdocProfile.station_status == "in_station"
    ).count()

    departments = []
    for dept, count in results:
        departments.append({
            "department": dept or "未指定",
            "checkin_count": count
        })

    return {
        "total_postdocs": total_postdocs,
        "total_checked_in": sum(d["checkin_count"] for d in departments),
        "departments": departments
    }


@router.post("/manual", response_model=CheckinResponse, summary="手动报到")
def manual_checkin(checkin_data: CheckinCreate, db: Session = Depends(get_db)):
    """手动为博士后创建报到记录"""
    user_id = checkin_data.user_id
    real_name = checkin_data.real_name
    employee_no = checkin_data.employee_no
    department = checkin_data.department

    if user_id:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
        if profile:
            if not real_name:
                real_name = user.real_name
            if not employee_no:
                employee_no = profile.employee_no
            if not department:
                department = profile.department

    record = Checkin(
        user_id=user_id,
        employee_no=employee_no,
        real_name=real_name,
        department=department,
        checkin_time=datetime.now(),
        checkin_method=checkin_data.checkin_method or "manual",
        status="checked_in"
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.post("/batch", response_model=MessageResponse, summary="批量报到")
def batch_checkin(batch_data: BatchCheckinRequest, db: Session = Depends(get_db)):
    """批量创建报到记录"""
    count = 0
    for uid in batch_data.user_ids:
        user = db.query(User).filter(User.id == uid).first()
        if not user:
            continue

        existing = db.query(Checkin).filter(
            Checkin.user_id == uid,
            Checkin.status == "checked_in"
        ).first()
        if existing:
            continue

        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == uid).first()
        record = Checkin(
            user_id=uid,
            employee_no=profile.employee_no if profile else None,
            real_name=user.real_name,
            department=profile.department if profile else None,
            checkin_time=datetime.now(),
            checkin_method="manual",
            status="checked_in"
        )
        db.add(record)
        count += 1

    db.commit()
    return MessageResponse(message=f"已批量报到{count}人")


@router.post("/batch-delete", response_model=MessageResponse, summary="批量删除报到记录")
def batch_delete_checkin(batch_data: BatchDeleteRequest, db: Session = Depends(get_db)):
    """批量删除报到记录"""
    records = db.query(Checkin).filter(Checkin.id.in_(batch_data.ids)).all()
    count = len(records)
    for record in records:
        db.delete(record)
    db.commit()
    return MessageResponse(message=f"已删除{count}条报到记录")


@router.delete("/{record_id}", response_model=MessageResponse, summary="删除报到记录")
def delete_checkin(record_id: int, db: Session = Depends(get_db)):
    """删除单条报到记录"""
    record = db.query(Checkin).filter(Checkin.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return MessageResponse(message="报到记录已删除")


@router.get("/qrcode", summary="获取报到二维码信息")
def get_qrcode_info(db: Session = Depends(get_db)):
    """生成报到二维码所需的信息（前端生成二维码）"""
    import secrets
    token = secrets.token_hex(16)
    return {"qrcode_token": token, "message": "请使用手机扫描二维码完成报到"}


@router.post("/qrcode-checkin", response_model=CheckinResponse, summary="二维码报到")
def qrcode_checkin(user_id: int = Query(...), db: Session = Depends(get_db)):
    """博士后通过扫描二维码进行报到"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    existing = db.query(Checkin).filter(
        Checkin.user_id == user_id,
        Checkin.status == "checked_in"
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="您已报到，无需重复报到")

    profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == user_id).first()
    record = Checkin(
        user_id=user_id,
        employee_no=profile.employee_no if profile else None,
        real_name=user.real_name,
        department=profile.department if profile else None,
        checkin_time=datetime.now(),
        checkin_method="qrcode",
        status="checked_in"
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


# ==================== 报到须知 ====================

@router.get("/notices", response_model=list[CheckinNoticeResponse], summary="获取报到须知列表")
def get_notices(db: Session = Depends(get_db)):
    """获取报到须知列表"""
    return db.query(CheckinNotice).order_by(CheckinNotice.created_at.desc()).all()


@router.get("/notices/active", response_model=list[CheckinNoticeResponse], summary="获取启用的报到须知")
def get_active_notices(db: Session = Depends(get_db)):
    """获取当前启用的报到须知"""
    return db.query(CheckinNotice).filter(CheckinNotice.is_active == True).all()


@router.post("/notices", response_model=CheckinNoticeResponse, summary="创建报到须知")
def create_notice(notice_data: CheckinNoticeCreate, db: Session = Depends(get_db)):
    """创建报到须知"""
    notice = CheckinNotice(**notice_data.model_dump())
    db.add(notice)
    db.commit()
    db.refresh(notice)
    return notice


@router.put("/notices/{notice_id}", response_model=CheckinNoticeResponse, summary="更新报到须知")
def update_notice(notice_id: int, notice_data: CheckinNoticeUpdate, db: Session = Depends(get_db)):
    """更新报到须知"""
    notice = db.query(CheckinNotice).filter(CheckinNotice.id == notice_id).first()
    if not notice:
        raise HTTPException(status_code=404, detail="须知不存在")

    update_data = notice_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(notice, key, value)
    db.commit()
    db.refresh(notice)
    return notice


@router.delete("/notices/{notice_id}", response_model=MessageResponse, summary="删除报到须知")
def delete_notice(notice_id: int, db: Session = Depends(get_db)):
    """删除报到须知"""
    notice = db.query(CheckinNotice).filter(CheckinNotice.id == notice_id).first()
    if not notice:
        raise HTTPException(status_code=404, detail="须知不存在")
    db.delete(notice)
    db.commit()
    return MessageResponse(message="报到须知已删除")
