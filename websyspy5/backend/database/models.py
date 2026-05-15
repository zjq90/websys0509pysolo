
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text, ForeignKey, Boolean, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

Base = declarative_base()


class UserRole(enum.Enum):
    ADMIN = "admin"
    STUDENT = "student"
    COLLEGE_ADMIN = "college_admin"
    EXPERT = "expert"


class ThesisStatus(enum.Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    COLLEGE_REVIEW = "college_review"
    UNIVERSITY_REVIEW = "university_review"
    APPROVED = "approved"
    REJECTED = "rejected"


class PlagiarismStatus(enum.Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ReviewStatus(enum.Enum):
    NOT_ASSIGNED = "not_assigned"
    ASSIGNED = "assigned"
    REVIEWING = "reviewing"
    COMPLETED = "completed"


class DegreeApplicationStatus(enum.Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    AUTO_APPROVED = "auto_approved"
    COLLEGE_REVIEW = "college_review"
    UNIVERSITY_REVIEW = "university_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    AWARDED = "awarded"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20))
    role = Column(Enum(UserRole), default=UserRole.STUDENT)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student = relationship("Student", back_populates="user", uselist=False)
    expert = relationship("Expert", back_populates="user", uselist=False)


class College(Base):
    __tablename__ = "colleges"

    id = Column(Integer, primary_key=True, index=True)
    college_code = Column(String(20), unique=True, index=True)
    college_name = Column(String(100), nullable=False)
    college_name_en = Column(String(200))
    contact_person = Column(String(50))
    contact_phone = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)

    students = relationship("Student", back_populates="college")
    majors = relationship("Major", back_populates="college")


class Major(Base):
    __tablename__ = "majors"

    id = Column(Integer, primary_key=True, index=True)
    major_code = Column(String(20), unique=True, index=True)
    major_name = Column(String(100), nullable=False)
    college_id = Column(Integer, ForeignKey("colleges.id"))
    degree_type = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

    college = relationship("College", back_populates="majors")
    students = relationship("Student", back_populates="major")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    student_id = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(50), nullable=False)
    gender = Column(String(10))
    birth_date = Column(Date)
    id_card = Column(String(18))
    college_id = Column(Integer, ForeignKey("colleges.id"))
    major_id = Column(Integer, ForeignKey("majors.id"))
    student_type = Column(String(50))
    enrollment_date = Column(Date)
    expected_graduation_date = Column(Date)
    actual_graduation_date = Column(Date)
    supervisor = Column(String(50))
    degree_application_status = Column(String(50))
    degree_awarded_date = Column(Date)
    degree_certificate_no = Column(String(50))
    graduation_certificate_no = Column(String(50))
    is_degree_awarded = Column(Boolean, default=False)
    is_graduated = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="student")
    college = relationship("College", back_populates="students")
    major = relationship("Major", back_populates="students")
    theses = relationship("Thesis", back_populates="student")
    degree_application = relationship("DegreeApplication", back_populates="student", uselist=False)
    research_achievements = relationship("ResearchAchievement", back_populates="student")
    academic_scores = relationship("AcademicScore", back_populates="student")


class Thesis(Base):
    __tablename__ = "theses"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    title = Column(String(200), nullable=False)
    title_en = Column(String(500))
    abstract = Column(Text)
    keywords = Column(String(200))
    file_path_pdf = Column(String(500))
    file_path_word = Column(String(500))
    submission_date = Column(Date)
    status = Column(Enum(ThesisStatus), default=ThesisStatus.DRAFT)
    college_review_date = Column(Date)
    college_reviewer = Column(String(50))
    college_review_comment = Column(Text)
    university_review_date = Column(Date)
    university_reviewer = Column(String(50))
    university_review_comment = Column(Text)
    is_archive_submitted = Column(Boolean, default=False)
    archive_submission_date = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student = relationship("Student", back_populates="theses")
    plagiarism_check = relationship("PlagiarismCheck", back_populates="thesis", uselist=False)
    blind_reviews = relationship("BlindReview", back_populates="thesis")


class PlagiarismCheck(Base):
    __tablename__ = "plagiarism_checks"

    id = Column(Integer, primary_key=True, index=True)
    thesis_id = Column(Integer, ForeignKey("theses.id"))
    check_batch_no = Column(String(50))
    submission_date = Column(Date)
    cnki_submission_id = Column(String(100))
    status = Column(Enum(PlagiarismStatus), default=PlagiarismStatus.PENDING)
    similarity_rate = Column(Float)
    check_report_path = Column(String(500))
    check_date = Column(Date)
    result_import_date = Column(Date)
    college_approved = Column(Boolean, default=False)
    college_approval_date = Column(Date)
    university_approved = Column(Boolean, default=False)
    university_approval_date = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    thesis = relationship("Thesis", back_populates="plagiarism_check")


class Expert(Base):
    __tablename__ = "experts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    expert_no = Column(String(20), unique=True, index=True)
    name = Column(String(50), nullable=False)
    title = Column(String(50))
    organization = Column(String(200))
    research_field = Column(String(200))
    phone = Column(String(20))
    email = Column(String(100))
    is_external = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="expert")
    blind_reviews = relationship("BlindReview", back_populates="expert")


class ReviewUnit(Base):
    __tablename__ = "review_units"

    id = Column(Integer, primary_key=True, index=True)
    unit_code = Column(String(50), unique=True, index=True)
    unit_name = Column(String(200), nullable=False)
    contact_person = Column(String(50))
    contact_phone = Column(String(20))
    contact_email = Column(String(100))
    address = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)


class BlindReview(Base):
    __tablename__ = "blind_reviews"

    id = Column(Integer, primary_key=True, index=True)
    thesis_id = Column(Integer, ForeignKey("theses.id"))
    expert_id = Column(Integer, ForeignKey("experts.id"))
    review_unit_id = Column(Integer, ForeignKey("review_units.id"))
    review_batch_no = Column(String(50))
    assignment_date = Column(Date)
    status = Column(Enum(ReviewStatus), default=ReviewStatus.NOT_ASSIGNED)
    score = Column(Float)
    review_comment = Column(Text)
    review_date = Column(Date)
    recommendation = Column(String(50))
    center_submission_id = Column(String(100))
    center_review_status = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    thesis = relationship("Thesis", back_populates="blind_reviews")
    expert = relationship("Expert", back_populates="blind_reviews")


class DegreeApplication(Base):
    __tablename__ = "degree_applications"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    application_date = Column(Date)
    status = Column(Enum(DegreeApplicationStatus), default=DegreeApplicationStatus.DRAFT)
    degree_type = Column(String(50))
    auto_audit_passed = Column(Boolean)
    auto_audit_comment = Column(Text)
    college_review_date = Column(Date)
    college_reviewer = Column(String(50))
    college_review_comment = Column(Text)
    university_review_date = Column(Date)
    university_reviewer = Column(String(50))
    university_review_comment = Column(Text)
    award_date = Column(Date)
    certificate_generated = Column(Boolean, default=False)
    certificate_generate_date = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student = relationship("Student", back_populates="degree_application")


class ResearchAchievement(Base):
    __tablename__ = "research_achievements"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    achievement_type = Column(String(50), nullable=False)
    title = Column(String(500), nullable=False)
    authors = Column(String(500))
    publication_date = Column(Date)
    publication_name = Column(String(200))
    journal_issn = Column(String(20))
    is_core_journal = Column(Boolean, default=False)
    patent_no = Column(String(50))
    award_level = Column(String(50))
    conference_name = Column(String(200))
    file_path = Column(String(500))
    status = Column(String(50), default="pending")
    reviewer = Column(String(50))
    review_date = Column(Date)
    review_comment = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student = relationship("Student", back_populates="research_achievements")


class AcademicScore(Base):
    __tablename__ = "academic_scores"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_name = Column(String(100), nullable=False)
    course_code = Column(String(50))
    credit = Column(Float)
    score = Column(Float)
    score_level = Column(String(20))
    semester = Column(String(50))
    exam_date = Column(Date)
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="academic_scores")


class DegreeSetting(Base):
    __tablename__ = "degree_settings"

    id = Column(Integer, primary_key=True, index=True)
    setting_key = Column(String(100), unique=True, index=True)
    setting_value = Column(Text)
    setting_type = Column(String(50))
    description = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ArchiveRequirement(Base):
    __tablename__ = "archive_requirements"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    deadline = Column(Date)
    is_active = Column(Boolean, default=True)
    created_by = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class CertificateTemplate(Base):
    __tablename__ = "certificate_templates"

    id = Column(Integer, primary_key=True, index=True)
    template_type = Column(String(50), nullable=False)
    template_name = Column(String(100), nullable=False)
    background_image_path = Column(String(500))
    content_config = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
