from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime

from backend.database import get_db
from backend.models.contract import Contract
from backend.models.property import Property
from backend.models.tenant import Tenant
from backend.schemas.contract import (
    ContractCreate, ContractUpdate, ContractResponse,
    RentSettingCreate, RentSettingUpdate, RentSettingResponse
)
from backend.models.rent import RentSetting, Bill

router = APIRouter(prefix="/contracts", tags=["合同管理"])


def generate_contract_number():
    now = datetime.now()
    return f"HT{now.strftime('%Y%m%d%H%M%S')}"


@router.post("", response_model=ContractResponse, summary="创建合同")
def create_contract(contract_in: ContractCreate, db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == contract_in.property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    db_tenant = db.query(Tenant).filter(Tenant.id == contract_in.tenant_id).first()
    if not db_tenant:
        raise HTTPException(status_code=404, detail="租客不存在")
    
    contract_data = contract_in.model_dump()
    if not contract_data.get("contract_number"):
        contract_data["contract_number"] = generate_contract_number()
    
    db_contract = Contract(**contract_data)
    db.add(db_contract)
    
    db_property.status = "rented"
    db_tenant.move_in_date = contract_in.start_date
    
    db.commit()
    db.refresh(db_contract)
    
    rent_setting = RentSetting(
        contract_id=db_contract.id,
        payment_cycle=contract_in.payment_cycle,
        rent_increase_rate=contract_in.rent_increase_rate,
        rent_increase_cycle=contract_in.rent_increase_cycle
    )
    db.add(rent_setting)
    db.commit()
    
    db_contract.tenant_name = db_tenant.name
    db_contract.tenant_phone = db_tenant.phone
    db_contract.property_address = db_property.address
    db_contract.lease_days_left = (db_contract.end_date - date.today()).days
    
    return db_contract


@router.get("", response_model=List[ContractResponse], summary="获取合同列表")
def get_contracts(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    tenant_id: Optional[int] = None,
    property_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Contract)
    if is_active is not None:
        query = query.filter(Contract.is_active == is_active)
    if tenant_id:
        query = query.filter(Contract.tenant_id == tenant_id)
    if property_id:
        query = query.filter(Contract.property_id == property_id)
    
    contracts = query.offset(skip).limit(limit).all()
    for c in contracts:
        if c.tenant:
            c.tenant_name = c.tenant.name
            c.tenant_phone = c.tenant.phone
        if c.property:
            c.property_address = c.property.address
        c.lease_days_left = (c.end_date - date.today()).days
    
    return contracts


@router.get("/{contract_id}", response_model=ContractResponse, summary="获取合同详情")
def get_contract(contract_id: int, db: Session = Depends(get_db)):
    db_contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not db_contract:
        raise HTTPException(status_code=404, detail="合同不存在")
    
    if db_contract.tenant:
        db_contract.tenant_name = db_contract.tenant.name
        db_contract.tenant_phone = db_contract.tenant.phone
    if db_contract.property:
        db_contract.property_address = db_contract.property.address
    db_contract.lease_days_left = (db_contract.end_date - date.today()).days
    
    return db_contract


@router.put("/{contract_id}", response_model=ContractResponse, summary="更新合同")
def update_contract(contract_id: int, contract_in: ContractUpdate, db: Session = Depends(get_db)):
    db_contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not db_contract:
        raise HTTPException(status_code=404, detail="合同不存在")
    update_data = contract_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_contract, key, value)
    db.commit()
    db.refresh(db_contract)
    return db_contract


@router.delete("/{contract_id}", summary="删除合同")
def delete_contract(contract_id: int, db: Session = Depends(get_db)):
    db_contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not db_contract:
        raise HTTPException(status_code=404, detail="合同不存在")
    
    if db_contract.property:
        db_contract.property.status = "vacant"
    
    db.delete(db_contract)
    db.commit()
    return {"message": "删除成功"}


@router.post("/{contract_id}/rent-settings", response_model=RentSettingResponse, summary="设置收租规则")
def create_rent_setting(contract_id: int, setting_in: RentSettingCreate, db: Session = Depends(get_db)):
    db_contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not db_contract:
        raise HTTPException(status_code=404, detail="合同不存在")
    
    existing = db.query(RentSetting).filter(RentSetting.contract_id == contract_id).first()
    if existing:
        update_data = setting_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(existing, key, value)
        db.commit()
        db.refresh(existing)
        return existing
    
    setting_data = setting_in.model_dump()
    setting_data["contract_id"] = contract_id
    db_setting = RentSetting(**setting_data)
    db.add(db_setting)
    db.commit()
    db.refresh(db_setting)
    return db_setting


@router.get("/{contract_id}/rent-settings", response_model=RentSettingResponse, summary="获取收租设置")
def get_rent_setting(contract_id: int, db: Session = Depends(get_db)):
    db_setting = db.query(RentSetting).filter(RentSetting.contract_id == contract_id).first()
    if not db_setting:
        raise HTTPException(status_code=404, detail="收租设置不存在")
    return db_setting
