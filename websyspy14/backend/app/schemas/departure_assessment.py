from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class DepartureAssessmentCreate(BaseModel):
    task_name: str
    assessment_date: Optional[str] = ""
    location: Optional[str] = ""
    participant_count: Optional[int] = 0
    completion_status: Optional[str] = "pending"
    assessment_type: Optional[str] = ""
    target_type: Optional[str] = ""
    description: Optional[str] = ""
    member_ids: Optional[List[int]] = []


class DepartureAssessmentUpdate(BaseModel):
    task_name: Optional[str] = None
    assessment_date: Optional[str] = None
    location: Optional[str] = None
    participant_count: Optional[int] = None
    completion_status: Optional[str] = None
    assessment_type: Optional[str] = None
    target_type: Optional[str] = None
    description: Optional[str] = None
    member_ids: Optional[List[int]] = None


class DepartureAssessmentMemberOut(BaseModel):
    id: int
    assessment_id: int
    user_id: int
    user_name: Optional[str] = ""
    target_status: Optional[str] = ""

    class Config:
        from_attributes = True


class DepartureAssessmentOut(BaseModel):
    id: int
    task_name: str
    assessment_date: Optional[str] = ""
    location: Optional[str] = ""
    participant_count: Optional[int] = 0
    completion_status: str
    assessment_type: Optional[str] = ""
    target_type: Optional[str] = ""
    description: Optional[str] = ""
    created_by: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    members: Optional[List[DepartureAssessmentMemberOut]] = []

    class Config:
        from_attributes = True
