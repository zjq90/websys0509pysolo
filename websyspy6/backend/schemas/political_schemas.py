from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List


class PoliticalStatusChangeBase(BaseModel):
    student_id: int
    new_status: str
    change_date: date
    remark: Optional[str] = None


class PoliticalStatusChangeCreate(PoliticalStatusChangeBase):
    pass


class PoliticalStatusChangeResponse(BaseModel):
    id: int
    student_id: int
    old_status: Optional[str] = None
    new_status: str
    change_date: date
    remark: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True


class PoliticalStatusStats(BaseModel):
    status: str
    count: int


class PoliticalStatusUpdate(BaseModel):
    new_status: str
    change_date: date
    remark: Optional[str] = None
