from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime

from backend.database import get_db
from backend.models.maintenance import Maintenance, Memo, Communication
from backend.models.property import Property
from backend.models.tenant import Tenant
from backend.schemas.maintenance import (
    MaintenanceCreate, MaintenanceUpdate, MaintenanceResponse,
    MemoCreate, MemoUpdate, MemoResponse,
    CommunicationCreate, CommunicationResponse
)

router = APIRouter(prefix="/maintenance", tags=["维修与备忘管理"])


@router.post("", response_model=MaintenanceResponse, summary="创建维修记录")
def create_maintenance(maintenance_in: MaintenanceCreate, db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == maintenance_in.property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    
    db_maintenance = Maintenance(**maintenance_in.model_dump())
    db.add(db_maintenance)
    db.commit()
    db.refresh(db_maintenance)
    
    if db_maintenance.property:
        db_maintenance.property_address = db_maintenance.property.address
    if db_maintenance.tenant:
        db_maintenance.tenant_name = db_maintenance.tenant.name
    
    return db_maintenance


@router.get("", response_model=List[MaintenanceResponse], summary="获取维修记录列表")
def get_maintenances(
    skip: int = 0,
    limit: int = 100,
    property_id: Optional[int] = None,
    status: Optional[str] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Maintenance)
    if property_id:
        query = query.filter(Maintenance.property_id == property_id)
    if status:
        query = query.filter(Maintenance.status == status)
    if category:
        query = query.filter(Maintenance.category == category)
    
    records = query.order_by(Maintenance.report_date.desc()).offset(skip).limit(limit).all()
    
    for record in records:
        if record.property:
            record.property_address = record.property.address
        if record.tenant:
            record.tenant_name = record.tenant.name
    
    return records


@router.get("/{maintenance_id}", response_model=MaintenanceResponse, summary="获取维修记录详情")
def get_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    db_record = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="维修记录不存在")
    
    if db_record.property:
        db_record.property_address = db_record.property.address
    if db_record.tenant:
        db_record.tenant_name = db_record.tenant.name
    
    return db_record


@router.put("/{maintenance_id}", response_model=MaintenanceResponse, summary="更新维修记录")
def update_maintenance(maintenance_id: int, maintenance_in: MaintenanceUpdate, db: Session = Depends(get_db)):
    db_record = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="维修记录不存在")
    
    update_data = maintenance_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)
    
    if maintenance_in.status == "completed" and not db_record.completed_date:
        db_record.completed_date = date.today()
    
    db.commit()
    db.refresh(db_record)
    return db_record


@router.delete("/{maintenance_id}", summary="删除维修记录")
def delete_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    db_record = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not db_record:
        raise HTTPException(status_code=404, detail="维修记录不存在")
    db.delete(db_record)
    db.commit()
    return {"message": "删除成功"}


@router.post("/memos", response_model=MemoResponse, summary="创建备忘/提醒事项")
def create_memo(memo_in: MemoCreate, db: Session = Depends(get_db)):
    db_memo = Memo(**memo_in.model_dump())
    db.add(db_memo)
    db.commit()
    db.refresh(db_memo)
    
    if db_memo.property:
        db_memo.property_address = db_memo.property.address
    if db_memo.tenant:
        db_memo.tenant_name = db_memo.tenant.name
    
    return db_memo


@router.get("/memos", response_model=List[MemoResponse], summary="获取备忘列表")
def get_memos(
    skip: int = 0,
    limit: int = 100,
    memo_type: Optional[str] = None,
    is_completed: Optional[int] = None,
    is_reminder: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Memo)
    if memo_type:
        query = query.filter(Memo.memo_type == memo_type)
    if is_completed is not None:
        query = query.filter(Memo.is_completed == is_completed)
    if is_reminder is not None:
        query = query.filter(Memo.is_reminder == is_reminder)
    
    memos = query.order_by(Memo.created_at.desc()).offset(skip).limit(limit).all()
    
    for memo in memos:
        if memo.property:
            memo.property_address = memo.property.address
        if memo.tenant:
            memo.tenant_name = memo.tenant.name
    
    return memos


@router.get("/memos/upcoming", response_model=List[MemoResponse], summary="获取即将到期的提醒事项")
def get_upcoming_memos(days: int = 7, db: Session = Depends(get_db)):
    today = date.today()
    end_date = today + datetime.timedelta(days=days)
    
    memos = db.query(Memo).filter(
        Memo.is_reminder == 1,
        Memo.is_completed == 0,
        Memo.reminder_date >= today,
        Memo.reminder_date <= end_date
    ).order_by(Memo.reminder_date.asc()).all()
    
    for memo in memos:
        if memo.property:
            memo.property_address = memo.property.address
        if memo.tenant:
            memo.tenant_name = memo.tenant.name
    
    return memos


@router.put("/memos/{memo_id}", response_model=MemoResponse, summary="更新备忘")
def update_memo(memo_id: int, memo_in: MemoUpdate, db: Session = Depends(get_db)):
    db_memo = db.query(Memo).filter(Memo.id == memo_id).first()
    if not db_memo:
        raise HTTPException(status_code=404, detail="备忘不存在")
    
    update_data = memo_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_memo, key, value)
    
    db.commit()
    db.refresh(db_memo)
    return db_memo


@router.delete("/memos/{memo_id}", summary="删除备忘")
def delete_memo(memo_id: int, db: Session = Depends(get_db)):
    db_memo = db.query(Memo).filter(Memo.id == memo_id).first()
    if not db_memo:
        raise HTTPException(status_code=404, detail="备忘不存在")
    db.delete(db_memo)
    db.commit()
    return {"message": "删除成功"}


@router.post("/communications", response_model=CommunicationResponse, summary="记录沟通历史")
def create_communication(comm_in: CommunicationCreate, db: Session = Depends(get_db)):
    db_tenant = db.query(Tenant).filter(Tenant.id == comm_in.tenant_id).first()
    if not db_tenant:
        raise HTTPException(status_code=404, detail="租客不存在")
    
    db_comm = Communication(**comm_in.model_dump())
    db.add(db_comm)
    db.commit()
    db.refresh(db_comm)
    
    if db_comm.tenant:
        db_comm.tenant_name = db_comm.tenant.name
    
    return db_comm


@router.get("/communications", response_model=List[CommunicationResponse], summary="获取沟通记录")
def get_communications(
    tenant_id: Optional[int] = None,
    contract_id: Optional[int] = None,
    comm_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Communication)
    if tenant_id:
        query = query.filter(Communication.tenant_id == tenant_id)
    if contract_id:
        query = query.filter(Communication.contract_id == contract_id)
    if comm_type:
        query = query.filter(Communication.comm_type == comm_type)
    
    comms = query.order_by(Communication.comm_date.desc()).all()
    
    for comm in comms:
        if comm.tenant:
            comm.tenant_name = comm.tenant.name
    
    return comms
