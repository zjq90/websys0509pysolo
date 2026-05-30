from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AcademicExchangeCreate(BaseModel):
    project_name: str
    project_type: Optional[str] = ""
    exchange_form: Optional[str] = ""
    destination: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    content: Optional[str] = ""
    budget: Optional[str] = ""


class AcademicExchangeUpdate(BaseModel):
    project_name: Optional[str] = None
    project_type: Optional[str] = None
    exchange_form: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    content: Optional[str] = None
    budget: Optional[str] = None


class AcademicExchangeReview(BaseModel):
    status: str
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""


class AcademicExchangeOut(BaseModel):
    id: int
    user_id: int
    project_name: str
    project_type: Optional[str] = ""
    exchange_form: Optional[str] = ""
    destination: Optional[str] = ""
    start_date: Optional[str] = ""
    end_date: Optional[str] = ""
    content: Optional[str] = ""
    budget: Optional[str] = ""
    status: str
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""
    reviewer: Optional[str] = ""
    review_time: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    user_name: Optional[str] = ""

    class Config:
        from_attributes = True
