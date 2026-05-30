from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TopicProposalCreate(BaseModel):
    title: str
    research_field: Optional[str] = ""
    research_content: Optional[str] = ""
    expected_outcome: Optional[str] = ""
    materials: Optional[str] = ""
    expert_name: Optional[str] = ""
    expert_title: Optional[str] = ""
    expert_unit: Optional[str] = ""
    expert_contact: Optional[str] = ""


class TopicProposalUpdate(BaseModel):
    title: Optional[str] = None
    research_field: Optional[str] = None
    research_content: Optional[str] = None
    expected_outcome: Optional[str] = None
    materials: Optional[str] = None
    expert_name: Optional[str] = None
    expert_title: Optional[str] = None
    expert_unit: Optional[str] = None
    expert_contact: Optional[str] = None


class TopicProposalReview(BaseModel):
    status: str
    review_result: Optional[str] = ""
    review_comment: Optional[str] = ""


class TopicProposalOut(BaseModel):
    id: int
    user_id: int
    title: str
    research_field: Optional[str] = ""
    research_content: Optional[str] = ""
    expected_outcome: Optional[str] = ""
    materials: Optional[str] = ""
    expert_name: Optional[str] = ""
    expert_title: Optional[str] = ""
    expert_unit: Optional[str] = ""
    expert_contact: Optional[str] = ""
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
