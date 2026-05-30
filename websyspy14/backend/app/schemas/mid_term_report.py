from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class MidTermReportCreate(BaseModel):
    title: str
    research_progress: Optional[str] = ""
    achievements: Optional[str] = ""
    problems: Optional[str] = ""
    next_plan: Optional[str] = ""
    materials: Optional[str] = ""
    expert_name: Optional[str] = ""
    expert_title: Optional[str] = ""
    expert_unit: Optional[str] = ""
    expert_contact: Optional[str] = ""


class MidTermReportUpdate(BaseModel):
    title: Optional[str] = None
    research_progress: Optional[str] = None
    achievements: Optional[str] = None
    problems: Optional[str] = None
    next_plan: Optional[str] = None
    materials: Optional[str] = None
    expert_name: Optional[str] = None
    expert_title: Optional[str] = None
    expert_unit: Optional[str] = None
    expert_contact: Optional[str] = None


class MidTermReportReview(BaseModel):
    status: str
    result_level: Optional[str] = ""
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""


class MidTermReportOut(BaseModel):
    id: int
    user_id: int
    title: str
    research_progress: Optional[str] = ""
    achievements: Optional[str] = ""
    problems: Optional[str] = ""
    next_plan: Optional[str] = ""
    materials: Optional[str] = ""
    expert_name: Optional[str] = ""
    expert_title: Optional[str] = ""
    expert_unit: Optional[str] = ""
    expert_contact: Optional[str] = ""
    status: str
    result_level: Optional[str] = ""
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""
    reviewer: Optional[str] = ""
    review_time: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    user_name: Optional[str] = ""

    class Config:
        from_attributes = True
