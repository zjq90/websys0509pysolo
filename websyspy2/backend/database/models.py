from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Text, Boolean, Date
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)  # admin, student
    name = Column(String(100), nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    avatar = Column(String(255))
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    is_active = Column(Boolean, default=True)
    
    student = relationship("Student", back_populates="user", uselist=False)


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    student_id = Column(String(20), unique=True, index=True, nullable=False)
    id_card = Column(String(18), unique=True, index=True)
    name = Column(String(100), nullable=False)
    gender = Column(String(10))
    birth_date = Column(Date)
    ethnicity = Column(String(50))
    political_status = Column(String(50))
    native_place = Column(String(100))
    address = Column(String(255))
    photo = Column(String(255))
    face_feature = Column(Text)
    
    enrollment_date = Column(Date)
    grade = Column(String(20))
    college = Column(String(100))
    major = Column(String(100))
    student_type = Column(String(50))  # 博士、硕士
    study_mode = Column(String(50))  # 全日制、非全日制
    tutor = Column(String(100))
    class_name = Column(String(100))
    
    status = Column(String(20), default="在读")  # 在读、休学、退学、毕业
    is_registered = Column(Boolean, default=False)
    is_paid = Column(Boolean, default=False)
    arrears_amount = Column(Float, default=0.0)
    
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    user = relationship("User", back_populates="student")
    enrollment = relationship("Enrollment", back_populates="student", uselist=False)
    registrations = relationship("Registration", back_populates="student")
    status_changes = relationship("StudentStatusChange", back_populates="student")
    payments = relationship("Payment", back_populates="student")
    education_records = relationship("EducationRecord", back_populates="student")
    awards = relationship("Award", back_populates="student")
    papers = relationship("Paper", back_populates="student")


class Enrollment(Base):
    __tablename__ = "enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    is_new_student = Column(Boolean, default=True)
    report_status = Column(String(20), default="未报到")  # 未报到、已报到、人脸验证通过
    face_verified = Column(Boolean, default=False)
    info_verified = Column(Boolean, default=False)
    report_date = Column(DateTime)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    student = relationship("Student", back_populates="enrollment")


class Registration(Base):
    __tablename__ = "registrations"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    semester = Column(String(50), nullable=False)
    academic_year = Column(String(20), nullable=False)
    register_date = Column(DateTime)
    status = Column(String(20), default="未注册")  # 未注册、已注册、审核中
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="registrations")


class StudentStatusChange(Base):
    __tablename__ = "student_status_changes"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    change_type = Column(String(50), nullable=False)  # 休学、复学、转学、退学、专业调整
    original_status = Column(String(50))
    new_status = Column(String(50))
    original_college = Column(String(100))
    new_college = Column(String(100))
    original_major = Column(String(100))
    new_major = Column(String(100))
    apply_date = Column(Date)
    approve_date = Column(Date)
    status = Column(String(20), default="待审核")  # 待审核、已通过、已拒绝
    applicant_id = Column(Integer)
    approver_id = Column(Integer)
    reason = Column(Text)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="status_changes")


class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    payment_no = Column(String(50), unique=True)
    amount = Column(Float, nullable=False)
    payment_type = Column(String(50))  # 学费、住宿费等
    academic_year = Column(String(20))
    payment_date = Column(Date)
    status = Column(String(20), default="已支付")
    source = Column(String(50))  # 导入、手动
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="payments")


class EducationRecord(Base):
    __tablename__ = "education_records"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    education_type = Column(String(50))  # 本科、硕士前置
    school = Column(String(100), nullable=False)
    major = Column(String(100))
    start_date = Column(Date)
    end_date = Column(Date)
    degree = Column(String(50))
    certificate_no = Column(String(100))
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="education_records")


class Award(Base):
    __tablename__ = "awards"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    award_name = Column(String(200), nullable=False)
    award_level = Column(String(50))  # 国家级、省级、校级
    award_date = Column(Date)
    awarding_org = Column(String(200))
    certificate_no = Column(String(100))
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="awards")


class Paper(Base):
    __tablename__ = "papers"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    paper_title = Column(String(300), nullable=False)
    journal_name = Column(String(200))
    publish_date = Column(Date)
    paper_type = Column(String(50))  # SCI、EI、核心等
    author_order = Column(Integer)
    corresponding_author = Column(Boolean, default=False)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="papers")


class Resume(Base):
    __tablename__ = "resumes"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    contact_phone = Column(String(20))
    contact_email = Column(String(100))
    emergency_contact = Column(String(100))
    emergency_phone = Column(String(20))
    skills = Column(Text)
    work_experience = Column(Text)
    research_direction = Column(String(200))
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class InfoChangeRequest(Base):
    __tablename__ = "info_change_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    change_type = Column(String(50), nullable=False)  # 基本信息、联系方式等
    field_name = Column(String(100))
    original_value = Column(Text)
    new_value = Column(Text)
    status = Column(String(20), default="待审核")  # 待审核、已通过、已拒绝
    apply_date = Column(DateTime, default=datetime.now)
    approve_date = Column(DateTime)
    approver_id = Column(Integer)
    remarks = Column(Text)
