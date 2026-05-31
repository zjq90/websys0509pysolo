from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime, date


class UtilityReadingBase(BaseModel):
    property_id: int
    contract_id: Optional[int] = None
    reading_type: str
    current_reading: float
    previous_reading: Optional[float] = 0
    reading_date: date
    price_per_unit: Optional[float] = 0
    image_path: Optional[str] = None
    notes: Optional[str] = None


class UtilityReadingCreate(UtilityReadingBase):
    pass


class UtilityReadingResponse(UtilityReadingBase):
    id: int
    usage: float
    total_cost: float
    created_at: datetime

    class Config:
        from_attributes = True


class TieredPricing(BaseModel):
    min_usage: float
    max_usage: Optional[float] = None
    price_per_unit: float


class UtilityPriceBase(BaseModel):
    utility_type: str
    price_name: str
    base_price: float
    tiered_pricing: Optional[List[TieredPricing]] = []
    is_active: Optional[bool] = True


class UtilityPriceCreate(UtilityPriceBase):
    pass


class UtilityPriceResponse(UtilityPriceBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UtilityBillBase(BaseModel):
    contract_id: int
    bill_period: str
    water_usage: Optional[float] = 0
    water_cost: Optional[float] = 0
    electricity_usage: Optional[float] = 0
    electricity_cost: Optional[float] = 0
    gas_usage: Optional[float] = 0
    gas_cost: Optional[float] = 0
    split_type: Optional[str] = "equal"
    split_count: Optional[int] = 1
    status: Optional[str] = "unpaid"
    image_path: Optional[str] = None
    notes: Optional[str] = None


class UtilityBillCreate(UtilityBillBase):
    pass


class UtilityBillResponse(UtilityBillBase):
    id: int
    total_cost: float
    per_person_cost: float
    tenant_name: Optional[str] = None
    property_address: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class UtilityCalcRequest(BaseModel):
    utility_type: str
    previous_reading: float
    current_reading: float
    price_id: int
