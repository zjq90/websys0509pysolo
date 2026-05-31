from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date


class MaintenanceBase(BaseModel):
    property_id: int
    contract_id: Optional[int] = None
    tenant_id: Optional[int] = None
    title: str
    description: str
    category: Optional[str] = "other"
    priority: Optional[str] = "normal"
    status: Optional[str] = "pending"
    cost: Optional[float] = 0
    cost_bearer: Optional[str] = "landlord"
    report_date: date
    scheduled_date: Optional[date] = None
    completed_date: Optional[date] = None
    handler: Optional[str] = None
    handler_phone: Optional[str] = None
    resolution: Optional[str] = None
    image_paths: Optional[str] = None
    notes: Optional[str] = None


class MaintenanceCreate(MaintenanceBase):
    pass


class MaintenanceUpdate(MaintenanceBase):
    property_id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


class MaintenanceResponse(MaintenanceBase):
    id: int
    property_address: Optional[str] = None
    tenant_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MemoBase(BaseModel):
    property_id: Optional[int] = None
    tenant_id: Optional[int] = None
    title: str
    content: str
    memo_type: Optional[str] = "note"
    reminder_date: Optional[date] = None
    is_reminder: Optional[int] = 0
    is_completed: Optional[int] = 0


class MemoCreate(MemoBase):
    pass


class MemoUpdate(MemoBase):
    title: Optional[str] = None
    content: Optional[str] = None
    is_completed: Optional[int] = None


class MemoResponse(MemoBase):
    id: int
    property_address: Optional[str] = None
    tenant_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CommunicationBase(BaseModel):
    tenant_id: int
    contract_id: Optional[int] = None
    comm_type: str
    content: str
    direction: Optional[str] = "sent"


class CommunicationCreate(CommunicationBase):
    pass


class CommunicationResponse(CommunicationBase):
    id: int
    tenant_name: Optional[str] = None
    comm_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True
