from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DepartureMaterialCreate(BaseModel):
    research_achievements: Optional[str] = ""
    papers: Optional[str] = ""
    research_report: Optional[str] = ""
    other_materials: Optional[str] = ""


class DepartureMaterialUpdate(BaseModel):
    research_achievements: Optional[str] = None
    papers: Optional[str] = None
    research_report: Optional[str] = None
    other_materials: Optional[str] = None


class DepartureMaterialReview(BaseModel):
    status: str
    result_level: Optional[str] = ""
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""


class DepartureMaterialOut(BaseModel):
    id: int
    user_id: int
    research_achievements: Optional[str] = ""
    papers: Optional[str] = ""
    research_report: Optional[str] = ""
    other_materials: Optional[str] = ""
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
