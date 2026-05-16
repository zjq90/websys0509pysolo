from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from io import BytesIO
from fastapi.responses import StreamingResponse
import pandas as pd

from ..database import get_db
from .. import models, schemas
from ..auth import get_current_admin_user, get_current_student_user, get_current_user

router = APIRouter(prefix="/api/warning", tags=["学业预警"])


@router.post("/items", response_model=schemas.WarningItemResponse, dependencies=[Depends(get_current_admin_user)])
def create_warning_item(
    item: schemas.WarningItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db_item = models.WarningItem(**item.dict(), created_by=current_user.id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@router.get("/items", response_model=List[schemas.WarningItemResponse])
def read_warning_items(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
    is_enabled: Optional[bool] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    query = db.query(models.WarningItem)
    if category:
        query = query.filter(models.WarningItem.category == category)
    if is_enabled is not None:
        query = query.filter(models.WarningItem.is_enabled == is_enabled)
    items = query.offset(skip).limit(limit).all()
    return items


@router.get("/items/{item_id}", response_model=schemas.WarningItemResponse)
def read_warning_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    item = db.query(models.WarningItem).filter(models.WarningItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Warning item not found")
    return item


@router.put("/items/{item_id}", response_model=schemas.WarningItemResponse, dependencies=[Depends(get_current_admin_user)])
def update_warning_item(
    item_id: int,
    item_update: schemas.WarningItemCreate,
    db: Session = Depends(get_db)
):
    item = db.query(models.WarningItem).filter(models.WarningItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Warning item not found")
    for field, value in item_update.dict(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/items/{item_id}", dependencies=[Depends(get_current_admin_user)])
def delete_warning_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.WarningItem).filter(models.WarningItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Warning item not found")
    item.is_enabled = False
    db.commit()
    return {"message": "Warning item deleted successfully"}


@router.post("/content-settings", response_model=schemas.WarningContentSettingResponse, dependencies=[Depends(get_current_admin_user)])
def create_warning_content_setting(
    setting: schemas.WarningContentSettingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    existing = db.query(models.WarningContentSetting).filter(
        models.WarningContentSetting.setting_key == setting.setting_key
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Setting key already exists")
    db_setting = models.WarningContentSetting(**setting.dict(), updated_by=current_user.id)
    db.add(db_setting)
    db.commit()
    db.refresh(db_setting)
    return db_setting


@router.get("/content-settings", response_model=List[schemas.WarningContentSettingResponse])
def read_warning_content_settings(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    settings = db.query(models.WarningContentSetting).offset(skip).limit(limit).all()
    return settings


@router.put("/content-settings/{setting_id}", response_model=schemas.WarningContentSettingResponse, dependencies=[Depends(get_current_admin_user)])
def update_warning_content_setting(
    setting_id: int,
    setting_update: schemas.WarningContentSettingCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    setting = db.query(models.WarningContentSetting).filter(
        models.WarningContentSetting.id == setting_id
    ).first()
    if setting is None:
        raise HTTPException(status_code=404, detail="Setting not found")
    for field, value in setting_update.dict(exclude_unset=True).items():
        setattr(setting, field, value)
    setting.updated_by = current_user.id
    db.commit()
    db.refresh(setting)
    return setting


@router.post("/records", response_model=schemas.WarningRecordResponse, dependencies=[Depends(get_current_admin_user)])
def create_warning_record(
    record: schemas.WarningRecordCreate,
    db: Session = Depends(get_db)
):
    db_record = models.WarningRecord(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/records", response_model=List[schemas.WarningRecordResponse])
def read_warning_records(
    query: schemas.WarningRecordQuery = Depends(),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    db_query = db.query(models.WarningRecord).join(models.Student)
    if query.start_date:
        db_query = db_query.filter(models.WarningRecord.send_time >= query.start_date)
    if query.end_date:
        db_query = db_query.filter(models.WarningRecord.send_time <= query.end_date)
    if query.warning_item_id:
        db_query = db_query.filter(models.WarningRecord.warning_item_id == query.warning_item_id)
    if query.category:
        db_query = db_query.filter(models.WarningRecord.category == query.category)
    if query.send_method:
        db_query = db_query.filter(models.WarningRecord.send_method == query.send_method)
    if query.is_read is not None:
        db_query = db_query.filter(models.WarningRecord.is_read == query.is_read)
    if query.department:
        db_query = db_query.filter(models.Student.department == query.department)
    if current_user.role == "student":
        student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
        if student:
            db_query = db_query.filter(models.WarningRecord.student_id == student.id)
    elif query.student_id:
        db_query = db_query.filter(models.WarningRecord.student_id == query.student_id)
    records = db_query.order_by(models.WarningRecord.send_time.desc()).offset(skip).limit(limit).all()
    return records


@router.get("/records/export")
def export_warning_records(
    query: schemas.WarningRecordQuery = Depends(),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    db_query = db.query(models.WarningRecord).join(models.Student)
    if query.start_date:
        db_query = db_query.filter(models.WarningRecord.send_time >= query.start_date)
    if query.end_date:
        db_query = db_query.filter(models.WarningRecord.send_time <= query.end_date)
    if query.warning_item_id:
        db_query = db_query.filter(models.WarningRecord.warning_item_id == query.warning_item_id)
    if query.category:
        db_query = db_query.filter(models.WarningRecord.category == query.category)
    if query.send_method:
        db_query = db_query.filter(models.WarningRecord.send_method == query.send_method)
    if query.is_read is not None:
        db_query = db_query.filter(models.WarningRecord.is_read == query.is_read)
    if query.department:
        db_query = db_query.filter(models.Student.department == query.department)
    records = db_query.all()
    data = []
    for record in records:
        data.append({
            "标题": record.title,
            "内容": record.content,
            "学生姓名": record.student.name if record.student else "",
            "学号": record.student.student_id if record.student else "",
            "院系": record.student.department if record.student else "",
            "分类": record.category,
            "发送方式": record.send_method,
            "发送时间": record.send_time.strftime("%Y-%m-%d %H:%M:%S"),
            "是否已读": "是" if record.is_read else "否",
            "状态": record.status
        })
    df = pd.DataFrame(data)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='预警记录')
    output.seek(0)
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=warning_records_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"}
    )


@router.get("/records/{record_id}", response_model=schemas.WarningRecordResponse)
def read_warning_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    record = db.query(models.WarningRecord).filter(models.WarningRecord.id == record_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Warning record not found")
    return record


@router.put("/records/{record_id}/read", response_model=schemas.WarningRecordResponse)
def mark_warning_record_as_read(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    record = db.query(models.WarningRecord).filter(models.WarningRecord.id == record_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Warning record not found")
    if current_user.role == "student":
        student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
        if not student or record.student_id != student.id:
            raise HTTPException(status_code=403, detail="Not authorized to read this warning")
    record.is_read = True
    record.read_time = datetime.now()
    db.commit()
    db.refresh(record)
    return record


@router.put("/records/{record_id}/handle", response_model=schemas.WarningRecordResponse, dependencies=[Depends(get_current_admin_user)])
def handle_warning_record(
    record_id: int,
    handle_note: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    record = db.query(models.WarningRecord).filter(models.WarningRecord.id == record_id).first()
    if record is None:
        raise HTTPException(status_code=404, detail="Warning record not found")
    record.status = "已处理"
    record.handler_id = current_user.id
    record.handle_time = datetime.now()
    record.handle_note = handle_note
    db.commit()
    db.refresh(record)
    return record


@router.post("/trigger/{item_id}", dependencies=[Depends(get_current_admin_user)])
def trigger_warning(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    warning_item = db.query(models.WarningItem).filter(models.WarningItem.id == item_id).first()
    if not warning_item or not warning_item.is_enabled:
        raise HTTPException(status_code=400, detail="Warning item not found or disabled")
    student_query = db.query(models.Student)
    if warning_item.applicable_departments:
        depts = warning_item.applicable_departments.split(',')
        student_query = student_query.filter(models.Student.department.in_(depts))
    if warning_item.applicable_majors:
        majors = warning_item.applicable_majors.split(',')
        student_query = student_query.filter(models.Student.major.in_(majors))
    if warning_item.applicable_grades:
        grades = warning_item.applicable_grades.split(',')
        student_query = student_query.filter(models.Student.grade.in_(grades))
    if warning_item.applicable_education_types:
        edu_types = warning_item.applicable_education_types.split(',')
        student_query = student_query.filter(models.Student.education_type.in_(edu_types))
    students = student_query.filter(models.Student.status == "在读").all()
    triggered_count = 0
    for student in students:
        existing = db.query(models.WarningRecord).filter(
            models.WarningRecord.warning_item_id == item_id,
            models.WarningRecord.student_id == student.id,
            models.WarningRecord.send_count < warning_item.send_count_limit
        ).first()
        if not existing:
            record = models.WarningRecord(
                warning_item_id=item_id,
                student_id=student.id,
                title=warning_item.name,
                content=warning_item.message_template.replace("{student_name}", student.name),
                category=warning_item.category
            )
            db.add(record)
            triggered_count += 1
    db.commit()
    return {"message": f"Warning triggered for {triggered_count} students"}
