
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[int] = None

class LoginRequest(BaseModel):
    username: str
    password: str

class DepartmentBase(BaseModel):
    name: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    description: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(DepartmentBase):
    pass

class DepartmentResponse(DepartmentBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str = Field(..., max_length=50)
    real_name: str = Field(..., max_length=50)
    employee_id: Optional[str] = Field(None, max_length=50)
    department_id: Optional[int] = None
    role: str = Field(..., max_length=20)
    phone: Optional[str] = Field(None, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    is_active: Optional[bool] = True

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    employee_id: Optional[str] = None
    department_id: Optional[int] = None
    role: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    is_active: Optional[bool] = None
    password: Optional[str] = None

class UserResponse(UserBase):
    id: int
    department: Optional[DepartmentResponse]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class StudentBase(BaseModel):
    student_id: str = Field(..., max_length=50)
    name: str = Field(..., max_length=50)
    gender: Optional[str] = Field(None, max_length=10)
    birthday: Optional[datetime] = None
    id_card: Optional[str] = Field(None, max_length=18)
    department_id: Optional[int] = None
    major: Optional[str] = Field(None, max_length=100)
    student_type: Optional[str] = Field(None, max_length=50)
    enrollment_date: Optional[datetime] = None
    graduation_date: Optional[datetime] = None
    degree: Optional[str] = Field(None, max_length=50)
    education_level: Optional[str] = Field(None, max_length=50)
    status: Optional[str] = Field("在读", max_length=20)
    tutor: Optional[str] = Field(None, max_length=50)
    phone: Optional[str] = Field(None, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    address: Optional[str] = Field(None, max_length=255)
    political_status: Optional[str] = Field(None, max_length=20)
    nationality: Optional[str] = Field("中国", max_length=20)
    native_place: Optional[str] = Field(None, max_length=100)
    marital_status: Optional[str] = Field(None, max_length=10)
    company: Optional[str] = Field(None, max_length=100)
    info_completed: Optional[bool] = False
    extra_fields: Optional[Dict[str, Any]] = None

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[datetime] = None
    id_card: Optional[str] = None
    department_id: Optional[int] = None
    major: Optional[str] = None
    student_type: Optional[str] = None
    enrollment_date: Optional[datetime] = None
    graduation_date: Optional[datetime] = None
    degree: Optional[str] = None
    education_level: Optional[str] = None
    status: Optional[str] = None
    tutor: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    political_status: Optional[str] = None
    nationality: Optional[str] = None
    native_place: Optional[str] = None
    marital_status: Optional[str] = None
    company: Optional[str] = None
    info_completed: Optional[bool] = None
    extra_fields: Optional[Dict[str, Any]] = None

class StudentResponse(StudentBase):
    id: int
    department: Optional[DepartmentResponse]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class OperationLogBase(BaseModel):
    operator_id: Optional[int] = None
    operator_name: Optional[str] = Field(None, max_length=50)
    operator_employee_id: Optional[str] = Field(None, max_length=50)
    operator_department: Optional[str] = Field(None, max_length=100)
    operation_type: str = Field(..., max_length=50)
    operation_keyword: Optional[str] = Field(None, max_length=200)
    operation_detail: Optional[str] = None
    ip_address: Optional[str] = Field(None, max_length=50)
    login_location: Optional[str] = Field(None, max_length=100)

class OperationLogCreate(OperationLogBase):
    pass

class OperationLogResponse(OperationLogBase):
    id: int
    operation_time: datetime

    class Config:
        from_attributes = True

class OperationLogQuery(BaseModel):
    operator_name: Optional[str] = None
    operation_type: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    keyword: Optional[str] = None
    page: int = 1
    page_size: int = 20

class ReportTemplateBase(BaseModel):
    name: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    report_type: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = None
    template_config: Dict[str, Any]
    is_default: Optional[bool] = False
    is_active: Optional[bool] = True

class ReportTemplateCreate(ReportTemplateBase):
    pass

class ReportTemplateUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    template_config: Optional[Dict[str, Any]] = None
    is_default: Optional[bool] = None
    is_active: Optional[bool] = None

class ReportTemplateResponse(ReportTemplateBase):
    id: int
    created_by: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class SystemConfigBase(BaseModel):
    config_key: str = Field(..., max_length=100)
    config_value: Optional[str] = None
    config_type: str = Field("string", max_length=20)
    description: Optional[str] = None
    category: Optional[str] = Field(None, max_length=50)

class SystemConfigCreate(SystemConfigBase):
    pass

class SystemConfigUpdate(BaseModel):
    config_value: Optional[str] = None
    config_type: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None

class SystemConfigResponse(SystemConfigBase):
    id: int
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class DataImportExportRecordBase(BaseModel):
    type: str = Field(..., max_length=10)
    data_type: str = Field(..., max_length=50)
    file_name: str = Field(..., max_length=255)
    file_size: Optional[float] = None
    total_count: Optional[int] = None
    success_count: Optional[int] = None
    fail_count: Optional[int] = None
    status: Optional[str] = Field("processing", max_length=20)
    error_message: Optional[str] = None
    operator_id: Optional[int] = None
    operator_name: Optional[str] = Field(None, max_length=50)

class DataImportExportRecordResponse(DataImportExportRecordBase):
    id: int
    start_time: datetime
    end_time: Optional[datetime]
    file_path: Optional[str]

    class Config:
        from_attributes = True

class StudentLoginConfigBase(BaseModel):
    student_type: str = Field(..., max_length=50)
    start_time: datetime
    end_time: datetime
    enabled_features: List[str] = []
    is_enabled: Optional[bool] = True
    description: Optional[str] = None

class StudentLoginConfigCreate(StudentLoginConfigBase):
    pass

class StudentLoginConfigUpdate(BaseModel):
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    enabled_features: Optional[List[str]] = None
    is_enabled: Optional[bool] = None
    description: Optional[str] = None

class StudentLoginConfigResponse(StudentLoginConfigBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class StudentBatchImportRequest(BaseModel):
    update_fields: Optional[List[str]] = None
    overwrite_existing: Optional[bool] = False

class StudentExportRequest(BaseModel):
    export_fields: Optional[List[str]] = None
    filters: Optional[Dict[str, Any]] = None

class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    data: List[Any]

class ApiResponse(BaseModel):
    code: int = 200
    message: str = "success"
    data: Optional[Any] = None
