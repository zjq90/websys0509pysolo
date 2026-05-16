from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional


class LeaveApplicationBase(BaseModel):
    leave_type: str
    start_date: date
    end_date: date
    days: int
    reason: Optional[str] = None


class LeaveApplicationCreate(LeaveApplicationBase):
    pass


class LeaveApplicationReview(BaseModel):
    status: str
    review_comment: Optional[str] = None


class LeaveApplicationResponse(BaseModel):
    id: int
    student_id: int
    leave_type: str
    start_date: date
    end_date: date
    days: int
    reason: Optional[str] = None
    status: str
    review_comment: Optional[str] = None
    review_date: Optional[datetime] = None
    is_cancelled: bool
    cancel_date: Optional[datetime] = None

    class Config:
        orm_mode = True


class LeaveCancel(BaseModel):
    cancel_reason: Optional[str] = None


class LeaveStats(BaseModel):
    total_applications: int
    pending_count: int
    approved_count: int
    rejected_count: int
    total_days: float
