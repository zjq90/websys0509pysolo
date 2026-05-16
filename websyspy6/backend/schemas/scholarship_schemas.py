from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List


class ScholarshipTypeBase(BaseModel):
    name: str
    category: Optional[str] = None
    amount: float
    description: Optional[str] = None
    criteria: Optional[str] = None


class ScholarshipTypeCreate(ScholarshipTypeBase):
    pass


class ScholarshipTypeUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    description: Optional[str] = None
    criteria: Optional[str] = None
    is_active: Optional[bool] = None


class ScholarshipTypeResponse(ScholarshipTypeBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class ScholarshipApplicationBase(BaseModel):
    scholarship_type_id: int
    reason: Optional[str] = None


class ScholarshipApplicationCreate(ScholarshipApplicationBase):
    pass


class ScholarshipApplicationReview(BaseModel):
    status: str
    review_comment: Optional[str] = None


class ScholarshipApplicationResponse(BaseModel):
    id: int
    student_id: int
    scholarship_type_id: int
    scholarship_type: ScholarshipTypeResponse
    application_date: datetime
    status: str
    reason: Optional[str] = None
    review_comment: Optional[str] = None
    review_date: Optional[datetime] = None
    certificate_generated: bool

    class Config:
        orm_mode = True


class StipendTypeBase(BaseModel):
    name: str
    category: Optional[str] = None
    amount: float
    description: Optional[str] = None
    criteria: Optional[str] = None


class StipendTypeCreate(StipendTypeBase):
    pass


class StipendTypeUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    description: Optional[str] = None
    criteria: Optional[str] = None
    is_active: Optional[bool] = None


class StipendTypeResponse(StipendTypeBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class StipendApplicationBase(BaseModel):
    stipend_type_id: int
    reason: Optional[str] = None


class StipendApplicationCreate(StipendApplicationBase):
    pass


class StipendApplicationReview(BaseModel):
    status: str
    review_comment: Optional[str] = None


class StipendApplicationResponse(BaseModel):
    id: int
    student_id: int
    stipend_type_id: int
    stipend_type: StipendTypeResponse
    application_date: datetime
    status: str
    reason: Optional[str] = None
    review_comment: Optional[str] = None
    review_date: Optional[datetime] = None
    certificate_generated: bool

    class Config:
        orm_mode = True
