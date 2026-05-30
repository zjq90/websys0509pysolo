from datetime import datetime, date
from typing import Optional, List, Any, Dict
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    full_name: str = Field(..., max_length=100)
    role: str = Field(..., pattern="^(admin|postdoc)$")
    department: Optional[str] = None
    postdoc_number: Optional[str] = None
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    department: Optional[str] = None
    phone: Optional[str] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class TokenData(BaseModel):
    username: Optional[str] = None


class AchievementTypeBase(BaseModel):
    code: str
    name: str
    description: Optional[str] = None
    fields: Optional[Dict[str, Any]] = None


class AchievementTypeCreate(AchievementTypeBase):
    pass


class AchievementTypeResponse(AchievementTypeBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class AchievementBase(BaseModel):
    achievement_type_id: int
    title: str
    content: Dict[str, Any]


class AchievementCreate(AchievementBase):
    pass


class AchievementUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[Dict[str, Any]] = None


class AchievementResponse(AchievementBase):
    id: int
    user_id: int
    status: str
    approval_time: Optional[datetime] = None
    approver_id: Optional[int] = None
    approval_comment: Optional[str] = None
    application_time: datetime
    is_editable: bool
    created_at: datetime
    updated_at: datetime
    owner: Optional[UserResponse] = None
    achievement_type: Optional[AchievementTypeResponse] = None
    approver: Optional[UserResponse] = None

    class Config:
        from_attributes = True


class ApprovalAction(BaseModel):
    status: str = Field(..., pattern="^(approved|rejected)$")
    comment: Optional[str] = None


class WorkflowTypeBase(BaseModel):
    code: str
    name: str
    description: Optional[str] = None


class WorkflowTypeCreate(WorkflowTypeBase):
    pass


class WorkflowTypeResponse(WorkflowTypeBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class WorkflowStepBase(BaseModel):
    step_order: int
    step_name: str
    approver_role: Optional[str] = None
    approver_department: Optional[str] = None
    is_optional: bool = False


class WorkflowStepCreate(WorkflowStepBase):
    pass


class WorkflowStepResponse(WorkflowStepBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class WorkflowBase(BaseModel):
    workflow_type_id: int
    name: str
    description: Optional[str] = None
    is_default: bool = False


class WorkflowCreate(WorkflowBase):
    steps: List[WorkflowStepCreate]


class WorkflowUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_default: Optional[bool] = None
    is_active: Optional[bool] = None
    steps: Optional[List[WorkflowStepCreate]] = None


class WorkflowResponse(WorkflowBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    workflow_type: Optional[WorkflowTypeResponse] = None
    steps: List[WorkflowStepResponse] = []

    class Config:
        from_attributes = True


class ApplicationBase(BaseModel):
    workflow_type_id: int
    workflow_id: int
    title: str
    content: Dict[str, Any]


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationApprovalResponse(BaseModel):
    id: int
    application_id: int
    step_order: int
    step_name: str
    approver_id: Optional[int] = None
    status: str
    comment: Optional[str] = None
    approval_time: Optional[datetime] = None
    created_at: datetime
    approver: Optional[UserResponse] = None

    class Config:
        from_attributes = True


class ApplicationResponse(ApplicationBase):
    id: int
    applicant_id: int
    current_step: int
    total_steps: int
    status: str
    application_time: datetime
    completion_time: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    applicant: Optional[UserResponse] = None
    workflow_type: Optional[WorkflowTypeResponse] = None
    workflow: Optional[WorkflowResponse] = None
    approval_records: List[ApplicationApprovalResponse] = []

    class Config:
        from_attributes = True


class ApplicationApprovalAction(BaseModel):
    status: str = Field(..., pattern="^(approved|rejected)$")
    comment: Optional[str] = None


class StatisticsItem(BaseModel):
    name: str
    count: int
    percentage: float


class DepartmentStatistics(BaseModel):
    department: str
    total: int
    by_type: List[StatisticsItem]
    by_person: List[StatisticsItem]


class PersonalStatistics(BaseModel):
    user_id: int
    user_name: str
    department: str
    total: int
    by_type: List[StatisticsItem]


class OverallStatistics(BaseModel):
    total_achievements: int
    approved_count: int
    pending_count: int
    rejected_count: int
    by_department: List[StatisticsItem]
    by_type: List[StatisticsItem]
