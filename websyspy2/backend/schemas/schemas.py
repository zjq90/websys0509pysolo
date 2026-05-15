from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    STUDENT = "student"

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    role: UserRole

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    avatar: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(UserBase):
    id: int
    avatar: Optional[str] = None
    created_at: datetime
    is_active: bool
    
    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class TokenData(BaseModel):
    username: Optional[str] = None

class StudentBase(BaseModel):
    student_id: str
    id_card: Optional[str] = None
    name: str
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    native_place: Optional[str] = None
    address: Optional[str] = None
    photo: Optional[str] = None
    
    enrollment_date: Optional[date] = None
    grade: Optional[str] = None
    college: Optional[str] = None
    major: Optional[str] = None
    student_type: Optional[str] = None
    study_mode: Optional[str] = None
    tutor: Optional[str] = None
    class_name: Optional[str] = None
    
    status: Optional[str] = "在读"

class StudentCreate(StudentBase):
    user_id: Optional[int] = None

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    native_place: Optional[str] = None
    address: Optional[str] = None
    photo: Optional[str] = None
    college: Optional[str] = None
    major: Optional[str] = None
    tutor: Optional[str] = None
    class_name: Optional[str] = None
    status: Optional[str] = None

class StudentResponse(StudentBase):
    id: int
    user_id: Optional[int] = None
    is_registered: bool
    is_paid: bool
    arrears_amount: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True

class EnrollmentBase(BaseModel):
    student_id: int
    is_new_student: bool = True
    report_status: str = "未报到"
    face_verified: bool = False
    info_verified: bool = False
    remarks: Optional[str] = None

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentUpdate(BaseModel):
    report_status: Optional[str] = None
    face_verified: Optional[bool] = None
    info_verified: Optional[bool] = None
    remarks: Optional[str] = None

class EnrollmentResponse(EnrollmentBase):
    id: int
    report_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        orm_mode = True

class RegistrationBase(BaseModel):
    student_id: int
    semester: str
    academic_year: str
    status: str = "未注册"
    remarks: Optional[str] = None

class RegistrationCreate(RegistrationBase):
    pass

class RegistrationUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None

class RegistrationResponse(RegistrationBase):
    id: int
    register_date: Optional[datetime] = None
    created_at: datetime
    
    class Config:
        orm_mode = True

class StudentStatusChangeBase(BaseModel):
    student_id: int
    change_type: str
    original_status: Optional[str] = None
    new_status: Optional[str] = None
    original_college: Optional[str] = None
    new_college: Optional[str] = None
    original_major: Optional[str] = None
    new_major: Optional[str] = None
    reason: Optional[str] = None
    remarks: Optional[str] = None

class StudentStatusChangeCreate(StudentStatusChangeBase):
    pass

class StudentStatusChangeUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None

class StudentStatusChangeResponse(StudentStatusChangeBase):
    id: int
    status: str
    apply_date: Optional[date] = None
    approve_date: Optional[date] = None
    applicant_id: Optional[int] = None
    approver_id: Optional[int] = None
    created_at: datetime
    
    class Config:
        orm_mode = True

class PaymentBase(BaseModel):
    student_id: int
    payment_no: Optional[str] = None
    amount: float
    payment_type: Optional[str] = None
    academic_year: Optional[str] = None
    payment_date: Optional[date] = None
    source: Optional[str] = None
    remarks: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None

class PaymentResponse(PaymentBase):
    id: int
    status: str
    created_at: datetime
    
    class Config:
        orm_mode = True

class EducationRecordBase(BaseModel):
    student_id: int
    education_type: Optional[str] = None
    school: str
    major: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    degree: Optional[str] = None
    certificate_no: Optional[str] = None
    remarks: Optional[str] = None

class EducationRecordCreate(EducationRecordBase):
    pass

class EducationRecordUpdate(BaseModel):
    education_type: Optional[str] = None
    school: Optional[str] = None
    major: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    degree: Optional[str] = None
    certificate_no: Optional[str] = None
    remarks: Optional[str] = None

class EducationRecordResponse(EducationRecordBase):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class AwardBase(BaseModel):
    student_id: int
    award_name: str
    award_level: Optional[str] = None
    award_date: Optional[date] = None
    awarding_org: Optional[str] = None
    certificate_no: Optional[str] = None
    remarks: Optional[str] = None

class AwardCreate(AwardBase):
    pass

class AwardUpdate(BaseModel):
    award_name: Optional[str] = None
    award_level: Optional[str] = None
    award_date: Optional[date] = None
    awarding_org: Optional[str] = None
    certificate_no: Optional[str] = None
    remarks: Optional[str] = None

class AwardResponse(AwardBase):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class PaperBase(BaseModel):
    student_id: int
    paper_title: str
    journal_name: Optional[str] = None
    publish_date: Optional[date] = None
    paper_type: Optional[str] = None
    author_order: Optional[int] = None
    corresponding_author: bool = False
    remarks: Optional[str] = None

class PaperCreate(PaperBase):
    pass

class PaperUpdate(BaseModel):
    paper_title: Optional[str] = None
    journal_name: Optional[str] = None
    publish_date: Optional[date] = None
    paper_type: Optional[str] = None
    author_order: Optional[int] = None
    corresponding_author: Optional[bool] = None
    remarks: Optional[str] = None

class PaperResponse(PaperBase):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class InfoChangeRequestBase(BaseModel):
    student_id: int
    change_type: str
    field_name: Optional[str] = None
    original_value: Optional[str] = None
    new_value: str
    remarks: Optional[str] = None

class InfoChangeRequestCreate(InfoChangeRequestBase):
    pass

class InfoChangeRequestUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None

class InfoChangeRequestResponse(InfoChangeRequestBase):
    id: int
    status: str
    apply_date: datetime
    approve_date: Optional[datetime] = None
    approver_id: Optional[int] = None
    
    class Config:
        orm_mode = True

class StudentQuery(BaseModel):
    name: Optional[str] = None
    student_id: Optional[str] = None
    college: Optional[str] = None
    major: Optional[str] = None
    student_type: Optional[str] = None
    status: Optional[str] = None
    grade: Optional[str] = None
    is_paid: Optional[bool] = None
    is_registered: Optional[bool] = None
    page: int = 1
    page_size: int = 20

class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    data: List

class FaceVerifyRequest(BaseModel):
    student_id: str
    face_image: str

class BatchImportResponse(BaseModel):
    success: int
    failed: int
    errors: List[str]

class ArrearsStatistics(BaseModel):
    total_students: int
    arrears_count: int
    paid_count: int
    total_arrears_amount: float
    arrears_rate: float

class StatisticsSummary(BaseModel):
    total_students: int
    registered_count: int
    unregistered_count: int
    paid_count: int
    unpaid_count: int
    total_arrears_amount: float
    college_distribution: dict
    grade_distribution: dict

class StudentListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    data: List[StudentResponse]

class PaymentListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    data: List[PaymentResponse]
