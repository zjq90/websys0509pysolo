"""
博士后进出站管理系统 - 进出站申请路由
处理进出站申请的创建、查询、审批、批量审核等
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.database import get_db
from app.models.models import Application, User, PostdocProfile
from app.schemas.schemas import (
    ApplicationCreate, ApplicationUpdate, ApplicationReview,
    ApplicationResponse, BatchReviewRequest, MessageResponse
)
from datetime import datetime

router = APIRouter(prefix="/api/applications", tags=["进出站申请管理"])


@router.post("/", response_model=ApplicationResponse, summary="创建进出站申请")
def create_application(app_data: ApplicationCreate, user_id: int = Query(...), db: Session = Depends(get_db)):
    """博士后创建进出站申请"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    application = Application(
        user_id=user_id,
        application_type=app_data.application_type.value,
        status="pending",
        employee_no=app_data.employee_no,
        department=app_data.department,
        station_type=app_data.station_type,
        application_date=app_data.application_date,
        entry_date=app_data.entry_date,
        expected_exit_date=app_data.expected_exit_date,
        extension_months=app_data.extension_months,
        reason=app_data.reason,
        remark=app_data.remark,
        materials=app_data.materials
    )
    db.add(application)
    db.commit()
    db.refresh(application)

    result = ApplicationResponse.model_validate(application)
    result.real_name = user.real_name
    return result


@router.get("/", summary="获取进出站申请列表")
def get_applications(
    application_type: str = None,
    status: str = None,
    keyword: str = None,
    user_id: int = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取进出站申请列表，支持按类型、状态、关键词筛选和分页"""
    query = db.query(Application, User.real_name).join(User, Application.user_id == User.id)

    if application_type and application_type != "all":
        query = query.filter(Application.application_type == application_type)
    if status and status != "all":
        query = query.filter(Application.status == status)
    if user_id:
        query = query.filter(Application.user_id == user_id)
    if keyword:
        keyword_filter = f"%{keyword}%"
        query = query.filter(
            (User.real_name.like(keyword_filter)) |
            (Application.employee_no.like(keyword_filter)) |
            (Application.department.like(keyword_filter)) |
            (Application.reason.like(keyword_filter))
        )

    total = query.count()
    total_pages = (total + page_size - 1) // page_size
    results = query.order_by(Application.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()

    items = []
    for app, real_name in results:
        item = ApplicationResponse.model_validate(app)
        item.real_name = real_name
        items.append(item.model_dump(mode="json"))

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/{app_id}", response_model=ApplicationResponse, summary="获取申请详情")
def get_application(app_id: int, db: Session = Depends(get_db)):
    """获取指定进出站申请详情"""
    result = db.query(Application, User.real_name).join(
        User, Application.user_id == User.id
    ).filter(Application.id == app_id).first()

    if not result:
        raise HTTPException(status_code=404, detail="申请不存在")

    app, real_name = result
    response = ApplicationResponse.model_validate(app)
    response.real_name = real_name
    return response


@router.put("/{app_id}", response_model=ApplicationResponse, summary="更新进出站申请")
def update_application(app_id: int, app_data: ApplicationUpdate, db: Session = Depends(get_db)):
    """更新进出站申请信息"""
    application = db.query(Application).filter(Application.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")

    if application.status != "pending":
        raise HTTPException(status_code=400, detail="只能修改待审批的申请")

    update_data = app_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(application, key, value)
    db.commit()
    db.refresh(application)
    return application


@router.delete("/{app_id}", response_model=MessageResponse, summary="删除进出站申请")
def delete_application(app_id: int, db: Session = Depends(get_db)):
    """删除进出站申请"""
    application = db.query(Application).filter(Application.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")
    db.delete(application)
    db.commit()
    return MessageResponse(message="申请已删除")


@router.put("/{app_id}/review", response_model=ApplicationResponse, summary="审批进出站申请")
def review_application(app_id: int, review_data: ApplicationReview, reviewer_id: int = Query(...), db: Session = Depends(get_db)):
    """管理员审批进出站申请"""
    application = db.query(Application).filter(Application.id == app_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="申请不存在")

    application.status = review_data.status.value
    application.review_comment = review_data.review_comment
    application.reviewer_id = reviewer_id
    application.review_time = datetime.now()

    if review_data.status.value == "approved":
        profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == application.user_id).first()
        if profile:
            if application.application_type == "entry":
                profile.station_status = "in_station"
                profile.entry_date = application.entry_date
                profile.expected_exit_date = application.expected_exit_date
                profile.employee_no = application.employee_no
                profile.department = application.department
                profile.station_type = application.station_type
            elif application.application_type == "early_exit":
                profile.station_status = "out_station"
                profile.actual_exit_date = datetime.now().date()
            elif application.application_type == "extension_exit":
                if profile.expected_exit_date and application.extension_months:
                    from dateutil.relativedelta import relativedelta
                    profile.expected_exit_date = profile.expected_exit_date + relativedelta(months=application.extension_months)
            elif application.application_type == "withdraw":
                profile.station_status = "withdrawn"
                profile.actual_exit_date = datetime.now().date()

    db.commit()
    db.refresh(application)

    user = db.query(User).filter(User.id == application.user_id).first()
    result = ApplicationResponse.model_validate(application)
    result.real_name = user.real_name if user else None
    return result


@router.post("/batch-review", response_model=MessageResponse, summary="批量审批进出站申请")
def batch_review(batch_data: BatchReviewRequest, reviewer_id: int = Query(...), db: Session = Depends(get_db)):
    """管理员批量审批进出站申请"""
    applications = db.query(Application).filter(
        Application.id.in_(batch_data.application_ids),
        Application.status == "pending"
    ).all()

    if not applications:
        raise HTTPException(status_code=404, detail="没有找到待审批的申请")

    for app in applications:
        app.status = batch_data.status.value
        app.review_comment = batch_data.review_comment
        app.reviewer_id = reviewer_id
        app.review_time = datetime.now()

        if batch_data.status.value == "approved":
            profile = db.query(PostdocProfile).filter(PostdocProfile.user_id == app.user_id).first()
            if profile:
                if app.application_type == "entry":
                    profile.station_status = "in_station"
                    profile.entry_date = app.entry_date
                    profile.expected_exit_date = app.expected_exit_date
                    profile.employee_no = app.employee_no
                    profile.department = app.department
                    profile.station_type = app.station_type
                elif app.application_type in ("early_exit", "withdraw"):
                    profile.station_status = "out_station" if app.application_type == "early_exit" else "withdrawn"
                    profile.actual_exit_date = datetime.now().date()

    db.commit()
    return MessageResponse(message=f"已批量审批{len(applications)}条申请")
