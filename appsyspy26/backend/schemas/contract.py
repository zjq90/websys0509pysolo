from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime, date


class ContractBase(BaseModel):
    property_id: int
    tenant_id: int
    contract_number: Optional[str] = None
    start_date: date
    end_date: date
    monthly_rent: float = Field(..., gt=0)
    deposit_amount: Optional[float] = 0
    payment_cycle: Optional[str] = "monthly"
    rent_increase_rate: Optional[float] = 0
    rent_increase_cycle: Optional[str] = "yearly"
    is_active: Optional[bool] = True
    contract_image: Optional[str] = None
    terms: Optional[str] = None


class ContractCreate(ContractBase):
    pass


class ContractUpdate(ContractBase):
    property_id: Optional[int] = None
    tenant_id: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    monthly_rent: Optional[float] = None


class ContractResponse(ContractBase):
    id: int
    tenant_name: Optional[str] = None
    tenant_phone: Optional[str] = None
    property_address: Optional[str] = None
    lease_days_left: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class AdditionalFee(BaseModel):
    name: str
    amount: float
    type: Optional[str] = "monthly"


class RentSettingBase(BaseModel):
    contract_id: int
    payment_cycle: Optional[str] = "monthly"
    due_day: Optional[int] = 1
    reminder_days: Optional[int] = 3
    rent_increase_rate: Optional[float] = 0
    rent_increase_cycle: Optional[str] = "yearly"
    late_fee_rate: Optional[float] = 0
    additional_fees: Optional[Dict[str, Any]] = {}


class RentSettingCreate(RentSettingBase):
    pass


class RentSettingUpdate(RentSettingBase):
    contract_id: Optional[int] = None


class RentSettingResponse(RentSettingBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
