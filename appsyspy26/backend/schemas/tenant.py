from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime, date


class TenantBase(BaseModel):
    name: str = Field(..., max_length=100)
    phone: str = Field(..., max_length=20)
    id_card: Optional[str] = None
    email: Optional[EmailStr] = None
    emergency_contact: Optional[str] = None
    emergency_phone: Optional[str] = None
    move_in_date: Optional[date] = None
    move_out_date: Optional[date] = None
    work_unit: Optional[str] = None
    notes: Optional[str] = None


class TenantCreate(TenantBase):
    pass


class TenantUpdate(TenantBase):
    name: Optional[str] = None
    phone: Optional[str] = None


class TenantResponse(TenantBase):
    id: int
    created_at: datetime
    updated_at: datetime
    lease_days_left: Optional[int] = None
    contract_status: Optional[str] = None

    class Config:
        from_attributes = True


class TenantImportItem(BaseModel):
    name: str
    phone: str
    notes: Optional[str] = None


class TenantImportRequest(BaseModel):
    contacts: List[TenantImportItem]
