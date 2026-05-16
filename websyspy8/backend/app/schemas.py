from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date


class UserBase(BaseModel):
    username: str = Field(..., max_length=50)
    real_name: str = Field(..., max_length=50)
    email: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    role: str = Field(..., max_length=20)
    department: Optional[str] = Field(None, max_length=100)


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class StudentBase(BaseModel):
    student_id: str = Field(..., max_length=20)
    name: str = Field(..., max_length=50)
    gender: Optional[str] = Field(None, max_length=10)
    birth_date: Optional[date] = None
    department: str = Field(..., max_length=100)
    major: str = Field(..., max_length=100)
    grade: str = Field(..., max_length=20)
    education_type: str = Field(..., max_length=50)
    study_length: int
    enrollment_date: Optional[date] = None
    expected_graduation_date: Optional[date] = None
    tutor: Optional[str] = Field(None, max_length=50)
    email: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    status: str = "在读"


class StudentCreate(StudentBase):
    user_id: Optional[int] = None


class StudentResponse(StudentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DepartmentBase(BaseModel):
    name: str = Field(..., max_length=100)
    code: str = Field(..., max_length=20)
    description: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class WarningItemBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = None
    category: str = Field(..., max_length=50)
    message_template: str
    send_count_limit: int = 1
    is_enabled: bool = True
    applicable_education_types: Optional[str] = None
    applicable_grades: Optional[str] = None
    applicable_study_lengths: Optional[str] = None
    applicable_departments: Optional[str] = None
    applicable_majors: Optional[str] = None
    specific_students: Optional[str] = None
    trigger_condition: Optional[str] = None


class WarningItemCreate(WarningItemBase):
    pass


class WarningItemResponse(WarningItemBase):
    id: int
    created_by: Optional[int]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WarningContentSettingBase(BaseModel):
    setting_key: str = Field(..., max_length=50)
    setting_name: str = Field(..., max_length=100)
    description: Optional[str] = None
    is_auto_feedback_progress: bool = False
    is_auto_remind_graduation: bool = False
    is_auto_remind_thesis: bool = False
    is_auto_remind_training_plan: bool = False
    is_auto_check_training_plan: bool = False
    is_auto_check_courses: bool = False
    is_auto_check_study_period: bool = False
    remind_days_before: int = 30
    check_frequency: str = "daily"
    is_enabled: bool = True


class WarningContentSettingCreate(WarningContentSettingBase):
    pass


class WarningContentSettingResponse(WarningContentSettingBase):
    id: int
    updated_at: datetime

    class Config:
        from_attributes = True


class WarningRecordBase(BaseModel):
    warning_item_id: Optional[int] = None
    student_id: int
    title: str = Field(..., max_length=200)
    content: str
    category: Optional[str] = Field(None, max_length=50)
    send_method: str = "system"
    status: str = "待处理"


class WarningRecordCreate(WarningRecordBase):
    pass


class WarningRecordResponse(WarningRecordBase):
    id: int
    send_time: datetime
    is_read: bool
    read_time: Optional[datetime]
    send_count: int
    handle_time: Optional[datetime]
    handle_note: Optional[str]
    student: Optional[StudentResponse]
    created_at: datetime

    class Config:
        from_attributes = True


class ProgressProcessBase(BaseModel):
    process_type: str = Field(..., max_length=50)
    process_name: str = Field(..., max_length=100)
    student_id: int
    current_stage: Optional[str] = Field(None, max_length=100)
    status: str = "进行中"
    start_time: Optional[datetime] = None
    expected_end_time: Optional[datetime] = None
    actual_end_time: Optional[datetime] = None


class ProgressProcessCreate(ProgressProcessBase):
    pass


class ProgressProcessResponse(ProgressProcessBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProgressStageBase(BaseModel):
    process_id: int
    stage_name: str = Field(..., max_length=100)
    stage_order: int
    handler_id: Optional[int] = None
    handler_name: Optional[str] = Field(None, max_length=50)
    status: str = "待处理"
    note: Optional[str] = None
    attachment_url: Optional[str] = Field(None, max_length=255)


class ProgressStageCreate(ProgressStageBase):
    pass


class ProgressStageResponse(ProgressStageBase):
    id: int
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProgressDetailResponse(BaseModel):
    process: ProgressProcessResponse
    stages: List[ProgressStageResponse]

    class Config:
        from_attributes = True


class WarningRecordQuery(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    warning_item_id: Optional[int] = None
    category: Optional[str] = None
    send_method: Optional[str] = None
    is_read: Optional[bool] = None
    department: Optional[str] = None
    student_id: Optional[int] = None


class CourseBase(BaseModel):
    course_code: str = Field(..., max_length=20)
    course_name: str = Field(..., max_length=100)
    credit: float
    course_type: Optional[str] = Field(None, max_length=50)
    department: Optional[str] = Field(None, max_length=100)


class CourseCreate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class StudentCourseBase(BaseModel):
    student_id: int
    course_id: int
    semester: Optional[str] = Field(None, max_length=20)
    score: Optional[float] = None
    is_passed: Optional[bool] = None
    study_year: Optional[str] = Field(None, max_length=20)


class StudentCourseCreate(StudentCourseBase):
    pass


class StudentCourseResponse(StudentCourseBase):
    id: int
    course: Optional[CourseResponse]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TrainingPlanBase(BaseModel):
    student_id: int
    plan_name: str = Field(..., max_length=100)
    plan_content: Optional[str] = None
    status: str = "待提交"


class TrainingPlanCreate(TrainingPlanBase):
    pass


class TrainingPlanResponse(TrainingPlanBase):
    id: int
    submitted_at: Optional[datetime]
    reviewed_at: Optional[datetime]
    review_note: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
