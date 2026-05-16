from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="user", uselist=False)
    admin = relationship("Admin", back_populates="user", uselist=False)


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    student_id = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(50), nullable=False)
    gender = Column(String(10))
    birth_date = Column(Date)
    department = Column(String(100))
    major = Column(String(100))
    grade = Column(String(20))
    class_name = Column(String(50))
    phone = Column(String(20))
    email = Column(String(100))
    political_status = Column(String(50), default="群众")
    political_status_date = Column(Date)
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("User", back_populates="student")
    scholarship_applications = relationship("ScholarshipApplication", back_populates="student")
    stipend_applications = relationship("StipendApplication", back_populates="student")
    assistant_applications = relationship("AssistantApplication", back_populates="student")
    loan_applications = relationship("LoanApplication", back_populates="student")
    leave_applications = relationship("LeaveApplication", back_populates="student")


class Admin(Base):
    __tablename__ = "admins"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    name = Column(String(50), nullable=False)
    department = Column(String(100))
    phone = Column(String(20))
    email = Column(String(100))
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("User", back_populates="admin")


class ScholarshipType(Base):
    __tablename__ = "scholarship_types"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50))
    amount = Column(Float, nullable=False)
    description = Column(Text)
    criteria = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    
    applications = relationship("ScholarshipApplication", back_populates="scholarship_type")


class ScholarshipApplication(Base):
    __tablename__ = "scholarship_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    scholarship_type_id = Column(Integer, ForeignKey("scholarship_types.id"))
    application_date = Column(DateTime, default=datetime.now)
    status = Column(String(20), default="待审核")
    reason = Column(Text)
    review_comment = Column(Text)
    review_date = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("admins.id"))
    certificate_generated = Column(Boolean, default=False)
    certificate_path = Column(String(255))
    
    student = relationship("Student", back_populates="scholarship_applications")
    scholarship_type = relationship("ScholarshipType", back_populates="applications")


class StipendType(Base):
    __tablename__ = "stipend_types"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50))
    amount = Column(Float, nullable=False)
    description = Column(Text)
    criteria = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    
    applications = relationship("StipendApplication", back_populates="stipend_type")


class StipendApplication(Base):
    __tablename__ = "stipend_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    stipend_type_id = Column(Integer, ForeignKey("stipend_types.id"))
    application_date = Column(DateTime, default=datetime.now)
    status = Column(String(20), default="待审核")
    reason = Column(Text)
    review_comment = Column(Text)
    review_date = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("admins.id"))
    certificate_generated = Column(Boolean, default=False)
    certificate_path = Column(String(255))
    
    student = relationship("Student", back_populates="stipend_applications")
    stipend_type = relationship("StipendType", back_populates="applications")


class AssistantPosition(Base):
    __tablename__ = "assistant_positions"
    
    id = Column(Integer, primary_key=True, index=True)
    position_type = Column(String(50), nullable=False)
    title = Column(String(100), nullable=False)
    department = Column(String(100))
    description = Column(Text)
    requirements = Column(Text)
    salary = Column(Float)
    max_applicants = Column(Integer, default=10)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    creator_id = Column(Integer, ForeignKey("admins.id"))
    
    applications = relationship("AssistantApplication", back_populates="position")


class AssistantApplication(Base):
    __tablename__ = "assistant_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    position_id = Column(Integer, ForeignKey("assistant_positions.id"))
    application_date = Column(DateTime, default=datetime.now)
    status = Column(String(20), default="待审核")
    resume = Column(Text)
    review_comment = Column(Text)
    review_date = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("admins.id"))
    salary_paid = Column(Boolean, default=False)
    salary_date = Column(DateTime)
    
    student = relationship("Student", back_populates="assistant_applications")
    position = relationship("AssistantPosition", back_populates="applications")


class PoliticalStatusChange(Base):
    __tablename__ = "political_status_changes"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    old_status = Column(String(50))
    new_status = Column(String(50), nullable=False)
    change_date = Column(Date, nullable=False)
    remark = Column(Text)
    recorder_id = Column(Integer, ForeignKey("admins.id"))
    created_at = Column(DateTime, default=datetime.now)


class LoanConfig(Base):
    __tablename__ = "loan_configs"
    
    id = Column(Integer, primary_key=True, index=True)
    year = Column(String(10), nullable=False)
    application_start = Column(Date, nullable=False)
    application_end = Column(Date, nullable=False)
    max_amount = Column(Float, default=12000)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    creator_id = Column(Integer, ForeignKey("admins.id"))


class LoanApplication(Base):
    __tablename__ = "loan_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    config_id = Column(Integer, ForeignKey("loan_configs.id"))
    application_date = Column(DateTime, default=datetime.now)
    amount = Column(Float, nullable=False)
    reason = Column(Text)
    family_income = Column(Float)
    family_members = Column(Integer)
    status = Column(String(20), default="待审核")
    review_comment = Column(Text)
    review_date = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("admins.id"))
    
    student = relationship("Student", back_populates="loan_applications")


class LeaveApplication(Base):
    __tablename__ = "leave_applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    leave_type = Column(String(50), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    days = Column(Integer, nullable=False)
    reason = Column(Text)
    status = Column(String(20), default="待审核")
    review_comment = Column(Text)
    review_date = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("admins.id"))
    is_cancelled = Column(Boolean, default=False)
    cancel_date = Column(DateTime)
    
    student = relationship("Student", back_populates="leave_applications")
