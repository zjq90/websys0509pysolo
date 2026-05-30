from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AcademicSeminarCreate(BaseModel):
    title: str
    speaker: Optional[str] = ""
    speaker_unit: Optional[str] = ""
    seminar_date: Optional[str] = ""
    location: Optional[str] = ""
    content: Optional[str] = ""


class AcademicSeminarUpdate(BaseModel):
    title: Optional[str] = None
    speaker: Optional[str] = None
    speaker_unit: Optional[str] = None
    seminar_date: Optional[str] = None
    location: Optional[str] = None
    content: Optional[str] = None
    status: Optional[str] = None


class AcademicSeminarReview(BaseModel):
    approval_status: str
    review_comment: Optional[str] = ""


class AcademicSeminarOut(BaseModel):
    id: int
    user_id: int
    title: str
    speaker: Optional[str] = ""
    speaker_unit: Optional[str] = ""
    seminar_date: Optional[str] = ""
    location: Optional[str] = ""
    content: Optional[str] = ""
    status: str
    approval_status: str
    reviewer: Optional[str] = ""
    review_comment: Optional[str] = ""
    review_time: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    user_name: Optional[str] = ""

    class Config:
        from_attributes = True
