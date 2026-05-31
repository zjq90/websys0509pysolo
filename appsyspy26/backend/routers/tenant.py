from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

from backend.database import get_db
from backend.models.tenant import Tenant
from backend.models.contract import Contract
from backend.schemas.tenant import (
    TenantCreate, TenantUpdate, TenantResponse,
    TenantImportRequest
)

router = APIRouter(prefix="/tenants", tags=["租客管理"])


@router.post("", response_model=TenantResponse, summary="添加租客")
def create_tenant(tenant_in: TenantCreate, db: Session = Depends(get_db)):
    db_tenant = Tenant(**tenant_in.model_dump())
    db.add(db_tenant)
    db.commit()
    db.refresh(db_tenant)
    return db_tenant


@router.post("/import", summary="批量导入租客（通讯录导入）")
def import_tenants(import_data: TenantImportRequest, db: Session = Depends(get_db)):
    imported = 0
    for item in import_data.contacts:
        existing = db.query(Tenant).filter(Tenant.phone == item.phone).first()
        if not existing:
            tenant = Tenant(
                name=item.name,
                phone=item.phone,
                notes=item.notes
            )
            db.add(tenant)
            imported += 1
    db.commit()
    return {"imported": imported, "total": len(import_data.contacts)}


@router.get("", response_model=List[TenantResponse], summary="获取租客列表")
def get_tenants(
    skip: int = 0,
    limit: int = 100,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Tenant)
    if keyword:
        query = query.filter(
            (Tenant.name.contains(keyword)) |
            (Tenant.phone.contains(keyword))
        )
    tenants = query.offset(skip).limit(limit).all()
    
    for tenant in tenants:
        active_contract = db.query(Contract).filter(
            Contract.tenant_id == tenant.id,
            Contract.is_active == True
        ).first()
        if active_contract:
            today = date.today()
            days_left = (active_contract.end_date - today).days
            tenant.lease_days_left = days_left
            tenant.contract_status = "active" if days_left > 0 else "expired"
    
    return tenants


@router.get("/{tenant_id}", response_model=TenantResponse, summary="获取租客详情")
def get_tenant(tenant_id: int, db: Session = Depends(get_db)):
    db_tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not db_tenant:
        raise HTTPException(status_code=404, detail="租客不存在")
    
    active_contract = db.query(Contract).filter(
        Contract.tenant_id == tenant_id,
        Contract.is_active == True
    ).first()
    if active_contract:
        today = date.today()
        days_left = (active_contract.end_date - today).days
        db_tenant.lease_days_left = days_left
        db_tenant.contract_status = "active" if days_left > 0 else "expired"
    
    return db_tenant


@router.put("/{tenant_id}", response_model=TenantResponse, summary="更新租客信息")
def update_tenant(tenant_id: int, tenant_in: TenantUpdate, db: Session = Depends(get_db)):
    db_tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not db_tenant:
        raise HTTPException(status_code=404, detail="租客不存在")
    update_data = tenant_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_tenant, key, value)
    db.commit()
    db.refresh(db_tenant)
    return db_tenant


@router.delete("/{tenant_id}", summary="删除租客")
def delete_tenant(tenant_id: int, db: Session = Depends(get_db)):
    db_tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not db_tenant:
        raise HTTPException(status_code=404, detail="租客不存在")
    db.delete(db_tenant)
    db.commit()
    return {"message": "删除成功"}
