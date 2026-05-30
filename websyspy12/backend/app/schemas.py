from datetime import datetime, date
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserBase(BaseModel):
    username: str
    real_name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: str
    employee_id: Optional[str] = None
    gender: Optional[str] = None
    id_card: Optional[str] = None
    department: Optional[str] = None
    title: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    gender: Optional[str] = None
    id_card: Optional[str] = None
    department: Optional[str] = None
    title: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class AdvisorProfileBase(BaseModel):
    department: Optional[str] = None
    discipline: Optional[str] = None
    research_area: Optional[str] = None
    mobile_station: Optional[str] = None
    workstation: Optional[str] = None
    title_level: Optional[str] = None
    qualifications: Optional[Dict[str, Any]] = None
    recruitment_status: Optional[str] = None


class AdvisorProfileCreate(AdvisorProfileBase):
    user_id: int


class AdvisorProfileUpdate(AdvisorProfileBase):
    is_in_library: Optional[bool] = None


class AdvisorProfileResponse(AdvisorProfileBase):
    id: int
    user_id: int
    is_in_library: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class StudentProfileBase(BaseModel):
    education: Optional[str] = None
    degree: Optional[str] = None
    graduation_school: Optional[str] = None
    graduation_major: Optional[str] = None
    graduation_date: Optional[date] = None
    research_achievements: Optional[Dict[str, Any]] = None


class StudentProfileCreate(StudentProfileBase):
    user_id: int


class StudentProfileUpdate(StudentProfileBase):
    pass


class StudentProfileResponse(StudentProfileBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class DepartmentBase(BaseModel):
    name: str
    code: Optional[str] = None
    description: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class DisciplineBase(BaseModel):
    name: str
    code: Optional[str] = None
    description: Optional[str] = None


class DisciplineCreate(DisciplineBase):
    pass


class DisciplineResponse(DisciplineBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class MobileStationBase(BaseModel):
    name: str
    code: Optional[str] = None
    type: Optional[str] = "station"
    description: Optional[str] = None


class MobileStationCreate(MobileStationBase):
    pass


class MobileStationResponse(MobileStationBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class RecruitmentSettingBase(BaseModel):
    name: str
    year: int
    start_time: datetime
    end_time: datetime
    advisor_application_start: datetime
    advisor_application_end: datetime
    is_active: Optional[bool] = False
    description: Optional[str] = None


class RecruitmentSettingCreate(RecruitmentSettingBase):
    pass


class RecruitmentSettingUpdate(BaseModel):
    name: Optional[str] = None
    year: Optional[int] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    advisor_application_start: Optional[datetime] = None
    advisor_application_end: Optional[datetime] = None
    is_active: Optional[bool] = None
    description: Optional[str] = None


class RecruitmentSettingResponse(RecruitmentSettingBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class AdvisorQualificationBase(BaseModel):
    type: str = "mobile"
    department: Optional[str] = None
    discipline: Optional[str] = None
    research_area: Optional[str] = None
    mobile_station: Optional[str] = None
    workstation: Optional[str] = None
    title: Optional[str] = None
    qualifications: Optional[Dict[str, Any]] = None
    year: int


class AdvisorQualificationCreate(AdvisorQualificationBase):
    pass


class AdvisorQualificationUpdate(BaseModel):
    type: Optional[str] = None
    department: Optional[str] = None
    discipline: Optional[str] = None
    research_area: Optional[str] = None
    mobile_station: Optional[str] = None
    workstation: Optional[str] = None
    title: Optional[str] = None
    qualifications: Optional[Dict[str, Any]] = None
    status: Optional[str] = None
    reject_reason: Optional[str] = None


class AdvisorQualificationResponse(AdvisorQualificationBase):
    id: int
    applicant_id: int
    applicant_name: Optional[str] = None
    status: str
    reject_reason: Optional[str] = None
    approver_id: Optional[int] = None
    approved_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class RecruitmentApplicationBase(BaseModel):
    type: str = "mobile"
    qualification_id: Optional[int] = None
    planned_quota: int = 1
    research_projects: Optional[Dict[str, Any]] = None
    recruitment_requirements: Optional[str] = None
    year: int


class RecruitmentApplicationCreate(RecruitmentApplicationBase):
    pass


class RecruitmentApplicationUpdate(BaseModel):
    type: Optional[str] = None
    planned_quota: Optional[int] = None
    research_projects: Optional[Dict[str, Any]] = None
    recruitment_requirements: Optional[str] = None
    status: Optional[str] = None
    reject_reason: Optional[str] = None


class RecruitmentApplicationResponse(RecruitmentApplicationBase):
    id: int
    advisor_id: int
    advisor_name: Optional[str] = None
    status: str
    reject_reason: Optional[str] = None
    approver_id: Optional[int] = None
    approved_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class PlanAdvisorBase(BaseModel):
    recruitment_id: int
    planned_quota: int = 1


class PlanAdvisorCreate(PlanAdvisorBase):
    pass


class PlanAdvisorResponse(PlanAdvisorBase):
    id: int
    plan_id: int
    recruitment: Optional[RecruitmentApplicationResponse] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class RecruitmentPlanBase(BaseModel):
    name: str
    type: str
    year: int
    start_date: date
    end_date: date
    description: Optional[str] = None
    advisor_ids: Optional[List[int]] = None


class RecruitmentPlanCreate(RecruitmentPlanBase):
    pass


class RecruitmentPlanUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    year: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None
    is_published: Optional[bool] = None
    advisor_ids: Optional[List[int]] = None


class RecruitmentPlanResponse(RecruitmentPlanBase):
    id: int
    is_published: bool
    published_at: Optional[datetime] = None
    created_by: Optional[int] = None
    plan_advisors: List[PlanAdvisorResponse] = []
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ApprovalProcessBase(BaseModel):
    name: str
    stages: List[Dict[str, Any]]
    is_active: Optional[bool] = True


class ApprovalProcessCreate(ApprovalProcessBase):
    pass


class ApprovalProcessUpdate(BaseModel):
    name: Optional[str] = None
    stages: Optional[List[Dict[str, Any]]] = None
    is_active: Optional[bool] = None


class ApprovalProcessResponse(ApprovalProcessBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ApplicationAttachmentBase(BaseModel):
    file_name: str
    file_path: str
    file_size: Optional[int] = None
    file_type: Optional[str] = None
    category: Optional[str] = None


class ApplicationAttachmentCreate(ApplicationAttachmentBase):
    application_id: int


class ApplicationAttachmentResponse(ApplicationAttachmentBase):
    id: int
    application_id: int
    uploaded_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ApprovalRecordBase(BaseModel):
    stage: str
    status: str
    comment: Optional[str] = None


class ApprovalRecordCreate(ApprovalRecordBase):
    application_id: int


class ApprovalRecordResponse(ApprovalRecordBase):
    id: int
    application_id: int
    approver_id: Optional[int] = None
    approver_name: Optional[str] = None
    approved_at: datetime
    model_config = ConfigDict(from_attributes=True)


class ApplicationBase(BaseModel):
    plan_id: int
    recruitment_id: int
    advisor_id: int
    year: int
    basic_info: Optional[Dict[str, Any]] = None
    research_achievements: Optional[Dict[str, Any]] = None
    scores: Optional[Dict[str, Any]] = None


class ApplicationCreate(ApplicationBase):
    pass


class ApplicationUpdate(BaseModel):
    status: Optional[str] = None
    current_stage: Optional[str] = None
    basic_info: Optional[Dict[str, Any]] = None
    research_achievements: Optional[Dict[str, Any]] = None
    scores: Optional[Dict[str, Any]] = None
    final_decision: Optional[str] = None


class ApplicationResponse(ApplicationBase):
    id: int
    student_id: int
    student_name: Optional[str] = None
    advisor_name: Optional[str] = None
    plan_name: Optional[str] = None
    status: str
    current_stage: str
    final_decision: Optional[str] = None
    attachments: List[ApplicationAttachmentResponse] = []
    approval_records: List[ApprovalRecordResponse] = []
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class NotificationBase(BaseModel):
    user_id: int
    type: str
    title: str
    content: Optional[str] = None
    related_type: Optional[str] = None
    related_id: Optional[int] = None


class NotificationCreate(NotificationBase):
    sender_id: Optional[int] = None


class NotificationResponse(NotificationBase):
    id: int
    sender_id: Optional[int] = None
    is_read: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class BatchApprovalRequest(BaseModel):
    ids: List[int]
    status: str
    reject_reason: Optional[str] = None


class BatchOperationRequest(BaseModel):
    ids: List[int]
