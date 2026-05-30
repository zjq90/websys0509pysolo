"""
博士后进出站管理系统 - Pydantic数据模式定义
用于请求/响应数据验证和序列化
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from enum import Enum


# ==================== 枚举类型 ====================

class RoleEnum(str, Enum):
    admin = "admin"
    postdoc = "postdoc"

class StationTypeEnum(str, Enum):
    workstation = "workstation"
    mobile_station = "mobile_station"

class StationStatusEnum(str, Enum):
    not_entered = "not_entered"
    in_station = "in_station"
    out_station = "out_station"
    withdrawn = "withdrawn"

class ApplicationTypeEnum(str, Enum):
    entry = "entry"
    early_exit = "early_exit"
    extension_exit = "extension_exit"
    withdraw = "withdraw"

class ApplicationStatusEnum(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    returned = "returned"

class ProjectTypeEnum(str, Enum):
    national = "national"
    provincial = "provincial"
    municipal = "municipal"
    enterprise = "enterprise"
    other = "other"

class AssessmentTypeEnum(str, Enum):
    opening = "opening"
    midterm = "midterm"
    exit = "exit"

class AssessmentStatusEnum(str, Enum):
    submitted = "submitted"
    under_review = "under_review"
    passed = "passed"
    failed = "failed"

class CheckinMethodEnum(str, Enum):
    qrcode = "qrcode"
    manual = "manual"


# ==================== 用户相关模式 ====================

class UserCreate(BaseModel):
    """创建用户请求"""
    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    password: str = Field(..., min_length=6, description="密码")
    real_name: str = Field(..., max_length=50, description="真实姓名")
    role: RoleEnum = Field(default=RoleEnum.postdoc, description="角色")
    phone: Optional[str] = None
    email: Optional[str] = None

class UserUpdate(BaseModel):
    """更新用户请求"""
    real_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    avatar: Optional[str] = None

class UserResponse(BaseModel):
    """用户响应"""
    id: int
    username: str
    real_name: str
    role: str
    phone: Optional[str] = None
    email: Optional[str] = None
    avatar: Optional[str] = None
    is_active: bool
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

class UserLogin(BaseModel):
    """用户登录请求"""
    username: str
    password: str

class TokenResponse(BaseModel):
    """Token响应"""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


# ==================== 博士后基本资料模式 ====================

class PostdocProfileCreate(BaseModel):
    """创建博士后基本资料"""
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    id_card: Optional[str] = None
    title_level: Optional[str] = None
    discipline: Optional[str] = None
    research_direction: Optional[str] = None
    supervisor: Optional[str] = None
    co_supervisor: Optional[str] = None
    station_status: Optional[str] = "not_entered"
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    actual_exit_date: Optional[date] = None

class PostdocProfileUpdate(BaseModel):
    """更新博士后基本资料"""
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    id_card: Optional[str] = None
    title_level: Optional[str] = None
    discipline: Optional[str] = None
    research_direction: Optional[str] = None
    supervisor: Optional[str] = None
    co_supervisor: Optional[str] = None
    station_status: Optional[str] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    actual_exit_date: Optional[date] = None

class PostdocProfileResponse(BaseModel):
    """博士后基本资料响应"""
    id: int
    user_id: int
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    nationality: Optional[str] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    id_card: Optional[str] = None
    title_level: Optional[str] = None
    discipline: Optional[str] = None
    research_direction: Optional[str] = None
    supervisor: Optional[str] = None
    co_supervisor: Optional[str] = None
    station_status: Optional[str] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    actual_exit_date: Optional[date] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 留学经历模式 ====================

class StudyAbroadCreate(BaseModel):
    country: Optional[str] = None
    university: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    research_topic: Optional[str] = None
    description: Optional[str] = None

class StudyAbroadUpdate(BaseModel):
    country: Optional[str] = None
    university: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    research_topic: Optional[str] = None
    description: Optional[str] = None

class StudyAbroadResponse(BaseModel):
    id: int
    profile_id: int
    country: Optional[str] = None
    university: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    research_topic: Optional[str] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 学习经历模式 ====================

class EducationCreate(BaseModel):
    school: Optional[str] = None
    major: Optional[str] = None
    degree: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None

class EducationUpdate(BaseModel):
    school: Optional[str] = None
    major: Optional[str] = None
    degree: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None

class EducationResponse(BaseModel):
    id: int
    profile_id: int
    school: Optional[str] = None
    major: Optional[str] = None
    degree: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 工作经历模式 ====================

class WorkExperienceCreate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None

class WorkExperienceUpdate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None

class WorkExperienceResponse(BaseModel):
    id: int
    profile_id: int
    company: Optional[str] = None
    position: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 科研项目模式 ====================

class ResearchProjectCreate(BaseModel):
    project_name: Optional[str] = None
    project_type: Optional[str] = None
    project_level: Optional[str] = None
    role: Optional[str] = None
    funding: Optional[float] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[str] = "ongoing"
    description: Optional[str] = None

class ResearchProjectUpdate(BaseModel):
    project_name: Optional[str] = None
    project_type: Optional[str] = None
    project_level: Optional[str] = None
    role: Optional[str] = None
    funding: Optional[float] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[str] = None
    description: Optional[str] = None

class ResearchProjectResponse(BaseModel):
    id: int
    profile_id: int
    project_name: Optional[str] = None
    project_type: Optional[str] = None
    project_level: Optional[str] = None
    role: Optional[str] = None
    funding: Optional[float] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[str] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 进出站申请模式 ====================

class ApplicationCreate(BaseModel):
    """创建进出站申请"""
    application_type: ApplicationTypeEnum
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    application_date: Optional[date] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    extension_months: Optional[int] = None
    reason: Optional[str] = None
    remark: Optional[str] = None
    materials: Optional[str] = None

class ApplicationUpdate(BaseModel):
    """更新进出站申请"""
    application_type: Optional[str] = None
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    application_date: Optional[date] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    extension_months: Optional[int] = None
    reason: Optional[str] = None
    remark: Optional[str] = None
    materials: Optional[str] = None

class ApplicationReview(BaseModel):
    """审批进出站申请"""
    status: ApplicationStatusEnum
    review_comment: Optional[str] = None

class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    application_type: str
    status: str
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    application_date: Optional[date] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None
    extension_months: Optional[int] = None
    reason: Optional[str] = None
    remark: Optional[str] = None
    review_comment: Optional[str] = None
    reviewer_id: Optional[int] = None
    review_time: Optional[datetime] = None
    materials: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    real_name: Optional[str] = None

    model_config = {"from_attributes": True}

class BatchReviewRequest(BaseModel):
    """批量审批请求"""
    application_ids: List[int]
    status: ApplicationStatusEnum
    review_comment: Optional[str] = None


# ==================== 报到模式 ====================

class CheckinCreate(BaseModel):
    """创建报到记录"""
    user_id: Optional[int] = None
    employee_no: Optional[str] = None
    real_name: Optional[str] = None
    department: Optional[str] = None
    checkin_method: Optional[str] = "manual"

class CheckinResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    employee_no: Optional[str] = None
    real_name: Optional[str] = None
    department: Optional[str] = None
    checkin_time: Optional[datetime] = None
    checkin_method: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

class BatchCheckinRequest(BaseModel):
    """批量报到请求"""
    user_ids: List[int]

class BatchDeleteRequest(BaseModel):
    """批量删除请求"""
    ids: List[int]


# ==================== 报到须知模式 ====================

class CheckinNoticeCreate(BaseModel):
    title: str
    content: str
    is_active: Optional[bool] = True

class CheckinNoticeUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_active: Optional[bool] = None

class CheckinNoticeResponse(BaseModel):
    id: int
    title: str
    content: str
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 考核设置模式 ====================

class AssessmentSettingCreate(BaseModel):
    assessment_type: AssessmentTypeEnum
    department: Optional[str] = None
    preset_date: Optional[date] = None
    duration_days: Optional[int] = 30
    reminder_days_before: Optional[int] = 7
    is_active: Optional[bool] = True

class AssessmentSettingUpdate(BaseModel):
    assessment_type: Optional[str] = None
    department: Optional[str] = None
    preset_date: Optional[date] = None
    duration_days: Optional[int] = None
    reminder_days_before: Optional[int] = None
    is_active: Optional[bool] = None

class AssessmentSettingResponse(BaseModel):
    id: int
    assessment_type: str
    department: Optional[str] = None
    preset_date: Optional[date] = None
    duration_days: Optional[int] = None
    reminder_days_before: Optional[int] = None
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


# ==================== 考核记录模式 ====================

class AssessmentCreate(BaseModel):
    assessment_type: AssessmentTypeEnum
    title: Optional[str] = None
    content: Optional[str] = None
    submit_date: Optional[date] = None
    materials: Optional[str] = None

class AssessmentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    submit_date: Optional[date] = None
    status: Optional[str] = None
    score: Optional[float] = None
    comment: Optional[str] = None
    materials: Optional[str] = None

class AssessmentResponse(BaseModel):
    id: int
    user_id: int
    assessment_type: str
    title: Optional[str] = None
    content: Optional[str] = None
    submit_date: Optional[date] = None
    status: Optional[str] = None
    score: Optional[float] = None
    comment: Optional[str] = None
    materials: Optional[str] = None
    reviewer_id: Optional[int] = None
    review_time: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    real_name: Optional[str] = None

    model_config = {"from_attributes": True}


# ==================== 出站条件模式 ====================

class ExitRequirementCreate(BaseModel):
    name: str
    description: Optional[str] = None
    requirement_type: Optional[str] = None
    min_count: Optional[int] = 1
    is_active: Optional[bool] = True

class ExitRequirementUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    requirement_type: Optional[str] = None
    min_count: Optional[int] = None
    is_active: Optional[bool] = None

class ExitRequirementResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    requirement_type: Optional[str] = None
    min_count: int
    is_active: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

class ExitRequirementRecordCreate(BaseModel):
    requirement_id: int
    completed_count: Optional[int] = 0
    evidence: Optional[str] = None
    remark: Optional[str] = None

class ExitRequirementRecordUpdate(BaseModel):
    completed_count: Optional[int] = None
    evidence: Optional[str] = None
    is_qualified: Optional[bool] = None
    remark: Optional[str] = None

class ExitRequirementRecordResponse(BaseModel):
    id: int
    user_id: int
    requirement_id: int
    completed_count: int
    evidence: Optional[str] = None
    is_qualified: bool
    remark: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    requirement_name: Optional[str] = None
    requirement_type: Optional[str] = None
    min_count: Optional[int] = None

    model_config = {"from_attributes": True}


# ==================== 统计分析模式 ====================

class StatisticsItem(BaseModel):
    """统计项"""
    name: str
    value: int

class StatisticsResponse(BaseModel):
    """统计响应"""
    dimension: str
    data: List[StatisticsItem]

class PostdocDetailResponse(BaseModel):
    """博士后详细信息响应(用于名单展示)"""
    id: int
    user_id: int
    real_name: Optional[str] = None
    employee_no: Optional[str] = None
    department: Optional[str] = None
    station_type: Optional[str] = None
    station_status: Optional[str] = None
    gender: Optional[str] = None
    discipline: Optional[str] = None
    title_level: Optional[str] = None
    political_status: Optional[str] = None
    entry_date: Optional[date] = None
    expected_exit_date: Optional[date] = None

    model_config = {"from_attributes": True}


# ==================== 通用响应模式 ====================

class MessageResponse(BaseModel):
    """通用消息响应"""
    message: str
    success: bool = True

class PaginatedResponse(BaseModel):
    """分页响应"""
    items: list
    total: int
    page: int
    page_size: int
    total_pages: int
