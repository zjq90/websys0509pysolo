from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date


class BillBase(BaseModel):
    contract_id: int
    bill_type: Optional[str] = "rent"
    period_start: date
    period_end: date
    due_date: date
    base_rent: Optional[float] = 0
    water_fee: Optional[float] = 0
    electricity_fee: Optional[float] = 0
    gas_fee: Optional[float] = 0
    internet_fee: Optional[float] = 0
    property_fee: Optional[float] = 0
    other_fees: Optional[float] = 0
    late_fee: Optional[float] = 0
    total_amount: float
    status: Optional[str] = "unpaid"
    notes: Optional[str] = None


class BillCreate(BillBase):
    pass


class BillUpdate(BaseModel):
    status: Optional[str] = None
    paid_amount: Optional[float] = 0
    payment_method: Optional[str] = None
    payment_date: Optional[date] = None
    payment_notes: Optional[str] = None


class BillResponse(BillBase):
    id: int
    bill_number: str
    paid_amount: float
    payment_method: Optional[str] = None
    payment_date: Optional[date] = None
    tenant_name: Optional[str] = None
    tenant_phone: Optional[str] = None
    property_address: Optional[str] = None
    days_overdue: Optional[int] = None
    reminder_count: int = 0
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaymentBase(BaseModel):
    bill_id: int
    amount: float = Field(..., gt=0)
    payment_method: str
    payment_date: date
    transaction_id: Optional[str] = None
    notes: Optional[str] = None


class PaymentCreate(PaymentBase):
    pass


class PaymentResponse(PaymentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ReminderBase(BaseModel):
    reminder_type: str
    contract_id: Optional[int] = None
    bill_id: Optional[int] = None
    title: str
    content: str
    reminder_date: date
    send_channel: Optional[str] = "app"


class ReminderCreate(ReminderBase):
    pass


class ReminderResponse(ReminderBase):
    id: int
    is_sent: bool
    sent_at: Optional[datetime] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ReminderTemplateBase(BaseModel):
    template_name: str
    template_type: str
    content: str
    is_builtin: Optional[bool] = False
    is_active: Optional[bool] = True


class ReminderTemplateCreate(ReminderTemplateBase):
    pass


class ReminderTemplateUpdate(ReminderTemplateBase):
    template_name: Optional[str] = None
    template_type: Optional[str] = None
    content: Optional[str] = None


class ReminderTemplateResponse(ReminderTemplateBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ReminderSendRequest(BaseModel):
    reminder_ids: List[int]
    channel: Optional[str] = "sms"


class ReminderBatchRequest(BaseModel):
    bill_ids: List[int]
    template_id: int
    channel: Optional[str] = "sms"


class DashboardStats(BaseModel):
    total_properties: int
    total_tenants: int
    active_contracts: int
    pending_rent_count: int
    overdue_count: int
    total_unpaid: float
    total_overdue: float
    month_income: float
    month_expected: float
    upcoming_reminders: int
    expiring_contracts: int

    class Config:
        from_attributes = True


class MonthlyReportItem(BaseModel):
    month: str
    expected_amount: float
    actual_amount: float
    unpaid_amount: float
    bill_count: int
    paid_count: int

    class Config:
        from_attributes = True
