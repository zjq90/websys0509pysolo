from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional


class AssistantPositionBase(BaseModel):
    position_type: str
    title: str
    department: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    salary: Optional[float] = None
    max_applicants: Optional[int] = 10


class AssistantPositionCreate(AssistantPositionBase):
    pass


class AssistantPositionUpdate(BaseModel):
    position_type: Optional[str] = None
    title: Optional[str] = None
    department: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    salary: Optional[float] = None
    max_applicants: Optional[int] = None
    is_active: Optional[bool] = None


class AssistantPositionResponse(AssistantPositionBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class AssistantApplicationBase(BaseModel):
    position_id: int
    resume: Optional[str] = None


class AssistantApplicationCreate(AssistantApplicationBase):
    pass


class AssistantApplicationReview(BaseModel):
    status: str
    review_comment: Optional[str] = None


class AssistantApplicationResponse(BaseModel):
    id: int
    student_id: int
    position_id: int
    position: AssistantPositionResponse
    application_date: datetime
    status: str
    resume: Optional[str] = None
    review_comment: Optional[str] = None
    review_date: Optional[datetime] = None
    salary_paid: bool
    salary_date: Optional[datetime] = None

    class Config:
        orm_mode = True


class SalaryPayment(BaseModel):
    application_id: int
    payment_date: date
