from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
import shutil
import uuid

from backend.database import get_db
from backend.models.utility import UtilityReading, UtilityPrice, UtilityBill
from backend.models.contract import Contract
from backend.schemas.utility import (
    UtilityReadingCreate, UtilityReadingResponse,
    UtilityPriceCreate, UtilityPriceResponse,
    UtilityBillCreate, UtilityBillResponse,
    UtilityCalcRequest
)
from backend.config import settings

router = APIRouter(prefix="/utilities", tags=["水电燃气费管理"])


@router.post("/prices", response_model=UtilityPriceResponse, summary="设置水电燃气单价（支持阶梯计价）")
def create_utility_price(price_in: UtilityPriceCreate, db: Session = Depends(get_db)):
    existing = db.query(UtilityPrice).filter(
        UtilityPrice.utility_type == price_in.utility_type,
        UtilityPrice.is_active == True
    ).first()
    if existing:
        existing.is_active = False
    
    db_price = UtilityPrice(**price_in.model_dump())
    db.add(db_price)
    db.commit()
    db.refresh(db_price)
    return db_price


@router.get("/prices", response_model=List[UtilityPriceResponse], summary="获取价格配置列表")
def get_utility_prices(
    utility_type: Optional[str] = None,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    query = db.query(UtilityPrice)
    if utility_type:
        query = query.filter(UtilityPrice.utility_type == utility_type)
    if is_active is not None:
        query = query.filter(UtilityPrice.is_active == is_active)
    return query.order_by(UtilityPrice.created_at.desc()).all()


def calculate_tiered_cost(usage: float, tiered_pricing: list, base_price: float) -> float:
    if not tiered_pricing:
        return usage * base_price
    
    total_cost = 0
    remaining_usage = usage
    
    for tier in sorted(tiered_pricing, key=lambda x: x["min_usage"]):
        min_u = tier.get("min_usage", 0)
        max_u = tier.get("max_usage")
        price = tier.get("price_per_unit", base_price)
        
        if max_u:
            tier_usage = min(remaining_usage, max_u - min_u)
        else:
            tier_usage = remaining_usage
        
        if tier_usage > 0:
            total_cost += tier_usage * price
            remaining_usage -= tier_usage
        
        if remaining_usage <= 0:
            break
    
    return total_cost


@router.post("/calculate", summary="计算水电燃气费用（支持阶梯计价）")
def calculate_utility_cost(calc_request: UtilityCalcRequest, db: Session = Depends(get_db)):
    price = db.query(UtilityPrice).filter(UtilityPrice.id == calc_request.price_id).first()
    if not price:
        raise HTTPException(status_code=404, detail="价格配置不存在")
    
    usage = calc_request.current_reading - calc_request.previous_reading
    if usage < 0:
        raise HTTPException(status_code=400, detail="当前读数不能小于上期读数")
    
    tiered_pricing = price.tiered_pricing or []
    total_cost = calculate_tiered_cost(usage, tiered_pricing, price.base_price)
    
    return {
        "utility_type": calc_request.utility_type,
        "previous_reading": calc_request.previous_reading,
        "current_reading": calc_request.current_reading,
        "usage": usage,
        "base_price": price.base_price,
        "tiered_pricing": tiered_pricing,
        "total_cost": round(total_cost, 2)
    }


@router.post("/readings", response_model=UtilityReadingResponse, summary="录入水电燃气表读数")
def create_utility_reading(reading_in: UtilityReadingCreate, db: Session = Depends(get_db)):
    usage = reading_in.current_reading - reading_in.previous_reading
    total_cost = usage * reading_in.price_per_unit
    
    reading_data = reading_in.model_dump()
    reading_data["usage"] = usage
    reading_data["total_cost"] = total_cost
    
    db_reading = UtilityReading(**reading_data)
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading


@router.post("/readings/{reading_id}/image", summary="上传缴费凭证照片")
def upload_utility_image(
    reading_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    db_reading = db.query(UtilityReading).filter(UtilityReading.id == reading_id).first()
    if not db_reading:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    file_ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
    file_name = f"{uuid.uuid4()}.{file_ext}"
    file_path = settings.UPLOAD_DIR / file_name
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    db_reading.image_path = str(file_path)
    db.commit()
    db.refresh(db_reading)
    
    return {"image_path": str(file_path)}


@router.get("/readings", response_model=List[UtilityReadingResponse], summary="获取抄表记录列表")
def get_utility_readings(
    property_id: Optional[int] = None,
    reading_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(UtilityReading)
    if property_id:
        query = query.filter(UtilityReading.property_id == property_id)
    if reading_type:
        query = query.filter(UtilityReading.reading_type == reading_type)
    return query.order_by(UtilityReading.reading_date.desc()).all()


@router.post("/bills", response_model=UtilityBillResponse, summary="生成水电燃气账单")
def create_utility_bill(bill_in: UtilityBillCreate, db: Session = Depends(get_db)):
    total_cost = (
        bill_in.water_cost +
        bill_in.electricity_cost +
        bill_in.gas_cost
    )
    
    per_person_cost = total_cost / max(bill_in.split_count, 1) if bill_in.split_count else total_cost
    
    bill_data = bill_in.model_dump()
    bill_data["total_cost"] = total_cost
    bill_data["per_person_cost"] = per_person_cost
    
    db_bill = UtilityBill(**bill_data)
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    
    if db_bill.contract and db_bill.contract.tenant:
        db_bill.tenant_name = db_bill.contract.tenant.name
    if db_bill.contract and db_bill.contract.property:
        db_bill.property_address = db_bill.contract.property.address
    
    return db_bill


@router.post("/bills/split", summary="按租客人数或房间数分摊公共费用")
def split_utility_bill(
    total_cost: float,
    split_type: str = "equal",
    split_count: int = 1,
    contract_ids: Optional[List[int]] = None,
    db: Session = Depends(get_db)
):
    if split_count <= 0:
        raise HTTPException(status_code=400, detail="分摊数量必须大于0")
    
    per_person = total_cost / split_count
    results = []
    
    if contract_ids:
        for cid in contract_ids:
            contract = db.query(Contract).filter(Contract.id == cid).first()
            if contract and contract.tenant:
                results.append({
                    "contract_id": cid,
                    "tenant_name": contract.tenant.name,
                    "property_address": contract.property.address if contract.property else "",
                    "amount": round(per_person, 2)
                })
    else:
        for i in range(split_count):
            results.append({
                "index": i + 1,
                "amount": round(per_person, 2)
            })
    
    return {
        "total_cost": total_cost,
        "split_count": split_count,
        "split_type": split_type,
        "per_person_cost": round(per_person, 2),
        "details": results
    }


@router.get("/bills", response_model=List[UtilityBillResponse], summary="获取水电燃气账单列表")
def get_utility_bills(
    contract_id: Optional[int] = None,
    bill_period: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(UtilityBill)
    if contract_id:
        query = query.filter(UtilityBill.contract_id == contract_id)
    if bill_period:
        query = query.filter(UtilityBill.bill_period == bill_period)
    if status:
        query = query.filter(UtilityBill.status == status)
    
    bills = query.order_by(UtilityBill.created_at.desc()).all()
    for bill in bills:
        if bill.contract and bill.contract.tenant:
            bill.tenant_name = bill.contract.tenant.name
        if bill.contract and bill.contract.property:
            bill.property_address = bill.contract.property.address
    
    return bills
