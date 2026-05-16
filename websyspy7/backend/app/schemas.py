from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional, List


class UserBase(BaseModel):
    username: str = Field(..., max_length=50, description="用户名")
    real_name: str = Field(..., max_length=50, description="真实姓名")
    email: Optional[str] = Field(None, max_length=100, description="邮箱")
    phone: Optional[str] = Field(None, max_length=20, description="电话")
    role: str = Field(..., max_length=20, description="角色：student/admin")


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=50, description="密码")


class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class DisciplineBase(BaseModel):
    code: str = Field(..., max_length=20, description="学科代码")
    name: str = Field(..., max_length=100, description="学科名称")
    type: str = Field(..., max_length=20, description="类型：学术学科/专业学位")
    level: Optional[str] = Field(None, max_length=20, description="级别")
    is_key: Optional[bool] = Field(False, description="是否重点学科")
    description: Optional[str] = Field(None, description="描述")
    college: Optional[str] = Field(None, max_length=100, description="所属学院")


class DisciplineCreate(DisciplineBase):
    pass


class DisciplineUpdate(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
    level: Optional[str] = None
    is_key: Optional[bool] = None
    description: Optional[str] = None
    college: Optional[str] = None


class DisciplineResponse(DisciplineBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_no: str = Field(..., max_length=20, description="学号")
    discipline_id: Optional[int] = None
    enrollment_date: Optional[date] = None
    grade: Optional[str] = Field(None, max_length=10, description="年级")
    advisor: Optional[str] = Field(None, max_length=50, description="导师")
    status: Optional[str] = Field("在读", max_length=20, description="状态")
    degree_type: Optional[str] = Field(None, max_length=20, description="学位类型")


class StudentCreate(StudentBase):
    user_id: int


class StudentResponse(StudentBase):
    id: int
    user: Optional[UserResponse]
    discipline: Optional[DisciplineResponse]

    class Config:
        from_attributes = True


class ThesisBase(BaseModel):
    title: str = Field(..., max_length=200, description="论文题目")
    abstract: Optional[str] = Field(None, description="摘要")
    keywords: Optional[str] = Field(None, max_length=200, description="关键词")
    submission_date: Optional[date] = None


class ThesisCreate(ThesisBase):
    student_id: int
    discipline_id: int


class ThesisUpdate(BaseModel):
    title: Optional[str] = None
    abstract: Optional[str] = None
    keywords: Optional[str] = None
    status: Optional[str] = None


class ThesisResponse(ThesisBase):
    id: int
    student_id: int
    discipline_id: int
    status: str
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class ThesisReviewBase(BaseModel):
    score: Optional[float] = Field(None, ge=0, le=100, description="分数")
    comment: Optional[str] = Field(None, description="评审意见")
    review_date: Optional[date] = None


class ThesisReviewCreate(ThesisReviewBase):
    thesis_id: int
    reviewer_id: int
    reviewer_name: str


class ThesisReviewUpdate(BaseModel):
    score: Optional[float] = None
    comment: Optional[str] = None
    status: Optional[str] = None


class ThesisReviewResponse(ThesisReviewBase):
    id: int
    thesis_id: int
    reviewer_id: int
    reviewer_name: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class ThesisDetailResponse(ThesisResponse):
    student: Optional[StudentResponse]
    discipline: Optional[DisciplineResponse]
    reviews: List[ThesisReviewResponse] = []

    class Config:
        from_attributes = True


class EnrollmentBase(BaseModel):
    year: int
    discipline_id: Optional[int] = None
    plan_count: Optional[int] = 0
    actual_count: Optional[int] = 0
    admitted_count: Optional[int] = 0


class EnrollmentCreate(EnrollmentBase):
    pass


class EnrollmentResponse(EnrollmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class GraduationBase(BaseModel):
    student_id: int
    student_name: str
    student_no: str
    graduation_date: Optional[date] = None
    degree_date: Optional[date] = None
    degree_certificate_no: Optional[str] = None
    graduation_certificate_no: Optional[str] = None
    status: Optional[str] = "待审核"


class GraduationCreate(GraduationBase):
    pass


class GraduationResponse(GraduationBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class StatisticsResponse(BaseModel):
    total_students: int
    total_disciplines: int
    total_theses: int
    enrollment_trend: List[dict]
    discipline_distribution: List[dict]
    graduation_statistics: List[dict]
    review_statistics: List[dict]
