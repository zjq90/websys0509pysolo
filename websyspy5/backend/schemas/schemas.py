
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, date
from enum import Enum


class UserRole(str, Enum):
    ADMIN = "admin"
    STUDENT = "student"
    COLLEGE_ADMIN = "college_admin"
    EXPERT = "expert"


class ThesisStatus(str, Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    COLLEGE_REVIEW = "college_review"
    UNIVERSITY_REVIEW = "university_review"
    APPROVED = "approved"
    REJECTED = "rejected"


class PlagiarismStatus(str, Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ReviewStatus(str, Enum):
    NOT_ASSIGNED = "not_assigned"
    ASSIGNED = "assigned"
    REVIEWING = "reviewing"
    COMPLETED = "completed"


class DegreeApplicationStatus(str, Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    AUTO_APPROVED = "auto_approved"
    COLLEGE_REVIEW = "college_review"
    UNIVERSITY_REVIEW = "university_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    AWARDED = "awarded"


class UserBase(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: UserRole = UserRole.STUDENT


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class TokenData(BaseModel):
    username: Optional[str] = None


class CollegeBase(BaseModel):
    college_code: str
    college_name: str
    college_name_en: Optional[str] = None
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None


class CollegeCreate(CollegeBase):
    pass


class CollegeResponse(CollegeBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class MajorBase(BaseModel):
    major_code: str
    major_name: str
    college_id: int
    degree_type: Optional[str] = None


class MajorCreate(MajorBase):
    pass


class MajorResponse(MajorBase):
    id: int
    college: Optional[CollegeResponse] = None

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_id: str
    name: str
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    id_card: Optional[str] = None
    college_id: int
    major_id: int
    student_type: Optional[str] = None
    enrollment_date: Optional[date] = None
    expected_graduation_date: Optional[date] = None
    supervisor: Optional[str] = None


class StudentCreate(StudentBase):
    user_id: Optional[int] = None
    username: Optional[str] = None
    password: Optional[str] = None


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    id_card: Optional[str] = None
    college_id: Optional[int] = None
    major_id: Optional[int] = None
    student_type: Optional[str] = None
    enrollment_date: Optional[date] = None
    expected_graduation_date: Optional[date] = None
    actual_graduation_date: Optional[date] = None
    supervisor: Optional[str] = None
    is_degree_awarded: Optional[bool] = None
    is_graduated: Optional[bool] = None


class StudentResponse(StudentBase):
    id: int
    actual_graduation_date: Optional[date] = None
    degree_awarded_date: Optional[date] = None
    degree_certificate_no: Optional[str] = None
    graduation_certificate_no: Optional[str] = None
    is_degree_awarded: bool
    is_graduated: bool
    user: Optional[UserResponse] = None
    college: Optional[CollegeResponse] = None
    major: Optional[MajorResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ThesisBase(BaseModel):
    title: str
    title_en: Optional[str] = None
    abstract: Optional[str] = None
    keywords: Optional[str] = None


class ThesisCreate(ThesisBase):
    student_id: int


class ThesisUpdate(BaseModel):
    title: Optional[str] = None
    title_en: Optional[str] = None
    abstract: Optional[str] = None
    keywords: Optional[str] = None
    file_path_pdf: Optional[str] = None
    file_path_word: Optional[str] = None
    status: Optional[ThesisStatus] = None


class ThesisResponse(ThesisBase):
    id: int
    student_id: int
    file_path_pdf: Optional[str] = None
    file_path_word: Optional[str] = None
    submission_date: Optional[date] = None
    status: ThesisStatus
    college_review_date: Optional[date] = None
    college_reviewer: Optional[str] = None
    university_review_date: Optional[date] = None
    university_reviewer: Optional[str] = None
    is_archive_submitted: bool
    archive_submission_date: Optional[date] = None
    student: Optional[StudentResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class PlagiarismCheckBase(BaseModel):
    thesis_id: int


class PlagiarismCheckCreate(PlagiarismCheckBase):
    pass


class PlagiarismCheckUpdate(BaseModel):
    check_batch_no: Optional[str] = None
    status: Optional[PlagiarismStatus] = None
    similarity_rate: Optional[float] = None
    check_report_path: Optional[str] = None
    check_date: Optional[date] = None
    college_approved: Optional[bool] = None
    university_approved: Optional[bool] = None


class PlagiarismCheckResponse(PlagiarismCheckBase):
    id: int
    check_batch_no: Optional[str] = None
    submission_date: Optional[date] = None
    cnki_submission_id: Optional[str] = None
    status: PlagiarismStatus
    similarity_rate: Optional[float] = None
    check_report_path: Optional[str] = None
    check_date: Optional[date] = None
    result_import_date: Optional[date] = None
    college_approved: bool
    university_approved: bool
    thesis: Optional[ThesisResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ExpertBase(BaseModel):
    expert_no: str
    name: str
    title: Optional[str] = None
    organization: Optional[str] = None
    research_field: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    is_external: bool = False


class ExpertCreate(ExpertBase):
    user_id: Optional[int] = None


class ExpertResponse(ExpertBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ReviewUnitBase(BaseModel):
    unit_code: str
    unit_name: str
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    contact_email: Optional[str] = None
    address: Optional[str] = None


class ReviewUnitCreate(ReviewUnitBase):
    pass


class ReviewUnitResponse(ReviewUnitBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class BlindReviewBase(BaseModel):
    thesis_id: int
    expert_id: int


class BlindReviewCreate(BlindReviewBase):
    review_unit_id: Optional[int] = None


class BlindReviewUpdate(BaseModel):
    status: Optional[ReviewStatus] = None
    score: Optional[float] = None
    review_comment: Optional[str] = None
    review_date: Optional[date] = None
    recommendation: Optional[str] = None


class BlindReviewResponse(BlindReviewBase):
    id: int
    review_unit_id: Optional[int] = None
    review_batch_no: Optional[str] = None
    assignment_date: Optional[date] = None
    status: ReviewStatus
    score: Optional[float] = None
    review_comment: Optional[str] = None
    review_date: Optional[date] = None
    recommendation: Optional[str] = None
    thesis: Optional[ThesisResponse] = None
    expert: Optional[ExpertResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class DegreeApplicationBase(BaseModel):
    student_id: int
    degree_type: str


class DegreeApplicationCreate(DegreeApplicationBase):
    pass


class DegreeApplicationUpdate(BaseModel):
    status: Optional[DegreeApplicationStatus] = None
    college_review_comment: Optional[str] = None
    university_review_comment: Optional[str] = None


class DegreeApplicationResponse(DegreeApplicationBase):
    id: int
    application_date: Optional[date] = None
    status: DegreeApplicationStatus
    auto_audit_passed: Optional[bool] = None
    auto_audit_comment: Optional[str] = None
    college_review_date: Optional[date] = None
    college_reviewer: Optional[str] = None
    university_review_date: Optional[date] = None
    university_reviewer: Optional[str] = None
    award_date: Optional[date] = None
    certificate_generated: bool
    student: Optional[StudentResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ResearchAchievementBase(BaseModel):
    achievement_type: str
    title: str
    authors: Optional[str] = None
    publication_date: Optional[date] = None
    publication_name: Optional[str] = None
    journal_issn: Optional[str] = None
    is_core_journal: bool = False
    patent_no: Optional[str] = None
    award_level: Optional[str] = None
    conference_name: Optional[str] = None


class ResearchAchievementCreate(ResearchAchievementBase):
    student_id: int


class ResearchAchievementUpdate(BaseModel):
    achievement_type: Optional[str] = None
    title: Optional[str] = None
    authors: Optional[str] = None
    publication_date: Optional[date] = None
    publication_name: Optional[str] = None
    journal_issn: Optional[str] = None
    is_core_journal: Optional[bool] = None
    patent_no: Optional[str] = None
    award_level: Optional[str] = None
    conference_name: Optional[str] = None
    file_path: Optional[str] = None
    status: Optional[str] = None
    review_comment: Optional[str] = None


class ResearchAchievementResponse(ResearchAchievementBase):
    id: int
    student_id: int
    file_path: Optional[str] = None
    status: str
    reviewer: Optional[str] = None
    review_date: Optional[date] = None
    student: Optional[StudentResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class AcademicScoreBase(BaseModel):
    course_name: str
    course_code: Optional[str] = None
    credit: Optional[float] = None
    score: Optional[float] = None
    score_level: Optional[str] = None
    semester: Optional[str] = None
    exam_date: Optional[date] = None


class AcademicScoreCreate(AcademicScoreBase):
    student_id: int


class AcademicScoreResponse(AcademicScoreBase):
    id: int
    student_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class DegreeSettingBase(BaseModel):
    setting_key: str
    setting_value: str
    setting_type: str
    description: Optional[str] = None


class DegreeSettingCreate(DegreeSettingBase):
    pass


class DegreeSettingResponse(DegreeSettingBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ArchiveRequirementBase(BaseModel):
    title: str
    content: str
    deadline: Optional[date] = None
    is_active: bool = True


class ArchiveRequirementCreate(ArchiveRequirementBase):
    pass


class ArchiveRequirementResponse(ArchiveRequirementBase):
    id: int
    created_by: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class CertificateTemplateBase(BaseModel):
    template_type: str
    template_name: str
    background_image_path: Optional[str] = None
    content_config: Optional[str] = None
    is_active: bool = True


class CertificateTemplateCreate(CertificateTemplateBase):
    pass


class CertificateTemplateResponse(CertificateTemplateBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class BatchOperationResponse(BaseModel):
    success: int
    failed: int
    message: str
