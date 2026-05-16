from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional


class LoanConfigBase(BaseModel):
    year: str
    application_start: date
    application_end: date
    max_amount: Optional[float] = 12000
    description: Optional[str] = None


class LoanConfigCreate(LoanConfigBase):
    pass


class LoanConfigUpdate(BaseModel):
    year: Optional[str] = None
    application_start: Optional[date] = None
    application_end: Optional[date] = None
    max_amount: Optional[float] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class LoanConfigResponse(LoanConfigBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class LoanApplicationBase(BaseModel):
    config_id: int
    amount: float
    reason: Optional[str] = None
    family_income: Optional[float] = None
    family_members: Optional[int] = None


class LoanApplicationCreate(LoanApplicationBase):
    pass


class LoanApplicationReview(BaseModel):
    status: str
    review_comment: Optional[str] = None


class LoanApplicationResponse(BaseModel):
    id: int
    student_id: int
    config_id: int
    config: LoanConfigResponse
    application_date: datetime
    amount: float
    reason: Optional[str] = None
    family_income: Optional[float] = None
    family_members: Optional[int] = None
    status: str
    review_comment: Optional[str] = None
    review_date: Optional[datetime] = None

    class Config:
        orm_mode = True


class LoanStats(BaseModel):
    total_applications: int
    pending_count: int
    approved_count: int
    rejected_count: int
    total_amount: float
    approved_amount: float
