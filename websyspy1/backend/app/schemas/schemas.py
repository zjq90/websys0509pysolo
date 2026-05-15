from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, date

class UserBase(BaseModel):
    username: str
    real_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(UserBase):
    id: int
    department_id: Optional[int] = None
    created_at: datetime
    is_active: bool
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class DepartmentBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class MajorBase(BaseModel):
    department_id: int
    name: str
    code: str
    degree_type: str
    description: Optional[str] = None
    enrollment_quota: Optional[int] = None

class MajorCreate(MajorBase):
    pass

class MajorResponse(MajorBase):
    id: int
    department: Optional[DepartmentResponse] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class TutorBase(BaseModel):
    user_id: int
    major_id: Optional[int] = None
    title: Optional[str] = None
    research_fields: Optional[str] = None
    achievements: Optional[str] = None
    contact_info: Optional[str] = None
    avatar: Optional[str] = None

class TutorCreate(TutorBase):
    pass

class TutorResponse(TutorBase):
    id: int
    is_active: bool
    user: Optional[UserResponse] = None
    major: Optional[MajorResponse] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class StudentBase(BaseModel):
    user_id: int
    id_card: Optional[str] = None
    student_number: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    ethnicity: Optional[str] = None
    political_status: Optional[str] = None
    undergraduate_school: Optional[str] = None
    undergraduate_major: Optional[str] = None
    address: Optional[str] = None
    avatar: Optional[str] = None

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    user: Optional[UserResponse] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class AdmissionPlanBase(BaseModel):
    year: int
    major_id: int
    degree_type: str
    admission_type: str
    plan_quota: int
    exam_subjects: Optional[str] = None
    requirements: Optional[str] = None
    remarks: Optional[str] = None
    is_published: Optional[bool] = False

class AdmissionPlanCreate(AdmissionPlanBase):
    pass

class AdmissionPlanResponse(AdmissionPlanBase):
    id: int
    major: Optional[MajorResponse] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ApplicationBase(BaseModel):
    student_id: int
    admission_plan_id: int
    major_id: int
    application_type: str
    degree_type: str
    documents: Optional[str] = None

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationReview(BaseModel):
    application_status: str
    review_comments: Optional[str] = None

class ApplicationResponse(ApplicationBase):
    id: int
    application_status: str
    application_time: datetime
    review_time: Optional[datetime] = None
    student: Optional[StudentResponse] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class ExamScoreBase(BaseModel):
    student_id: int
    application_id: Optional[int] = None
    exam_type: str
    subject_name: str
    score: float
    full_score: Optional[float] = 100
    exam_date: Optional[date] = None
    is_published: Optional[bool] = False

class ExamScoreCreate(ExamScoreBase):
    pass

class ExamScoreResponse(ExamScoreBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class RetestBase(BaseModel):
    application_id: int
    retest_time: datetime
    retest_location: Optional[str] = None
    retest_content: Optional[str] = None
    interviewers: Optional[str] = None
    retest_result: Optional[str] = None
    retest_score: Optional[float] = None

class RetestCreate(RetestBase):
    pass

class RetestResponse(RetestBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class RecommendationBase(BaseModel):
    student_id: int
    recommendation_type: str
    application_id: Optional[int] = None
    university_from: Optional[str] = None
    university_to: Optional[str] = None
    recommendation_letter: Optional[str] = None

class RecommendationCreate(RecommendationBase):
    pass

class RecommendationResponse(RecommendationBase):
    id: int
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class AdjustmentBase(BaseModel):
    student_id: int
    original_application_id: Optional[int] = None
    target_major_id: int
    adjustment_type: Optional[str] = None
    remarks: Optional[str] = None

class AdjustmentCreate(AdjustmentBase):
    pass

class AdjustmentResponse(AdjustmentBase):
    id: int
    status: str
    apply_time: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True

class EnrollmentBase(BaseModel):
    student_id: int
    application_id: Optional[int] = None
    major_id: int
    tutor_id: Optional[int] = None
    degree_type: str
    enrollment_type: str
    enrollment_status: Optional[str] = "proposed"
    enrollment_date: Optional[date] = None
    student_number: Optional[str] = None
    remarks: Optional[str] = None

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentResponse(EnrollmentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class NoticeBase(BaseModel):
    title: str
    content: str
    notice_type: Optional[str] = "other"
    is_published: Optional[bool] = False

class NoticeCreate(NoticeBase):
    pass

class NoticeResponse(NoticeBase):
    id: int
    publisher_id: Optional[int] = None
    publish_time: datetime
    view_count: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class FAQBase(BaseModel):
    student_id: int
    question: str
    is_public: Optional[bool] = False

class FAQCreate(FAQBase):
    pass

class FAQAnswer(BaseModel):
    answer: str

class FAQResponse(FAQBase):
    id: int
    answer: Optional[str] = None
    answerer_id: Optional[int] = None
    question_time: datetime
    answer_time: Optional[datetime] = None
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class ExamSubjectBase(BaseModel):
    subject_code: str
    subject_name: str
    major_id: Optional[int] = None
    is_self_proposed: Optional[bool] = True
    full_score: Optional[float] = 150
    description: Optional[str] = None
    syllabus: Optional[str] = None
    reference_books: Optional[str] = None

class ExamSubjectCreate(ExamSubjectBase):
    pass

class ExamSubjectResponse(ExamSubjectBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
