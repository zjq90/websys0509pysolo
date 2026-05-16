from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Float, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50), nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    role = Column(String(20), nullable=False)
    department = Column(String(100))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True)


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(50), nullable=False)
    gender = Column(String(10))
    birth_date = Column(Date)
    user_id = Column(Integer, ForeignKey("users.id"))
    department = Column(String(100), nullable=False)
    major = Column(String(100), nullable=False)
    grade = Column(String(20), nullable=False)
    education_type = Column(String(50), nullable=False)
    study_length = Column(Integer, nullable=False)
    enrollment_date = Column(Date)
    expected_graduation_date = Column(Date)
    tutor = Column(String(50))
    email = Column(String(100))
    phone = Column(String(20))
    status = Column(String(20), default="在读")
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    user = relationship("User")


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())


class Major(Base):
    __tablename__ = "majors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())


class WarningItem(Base):
    __tablename__ = "warning_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    category = Column(String(50), nullable=False)
    message_template = Column(Text, nullable=False)
    send_count_limit = Column(Integer, default=1)
    is_enabled = Column(Boolean, default=True)
    applicable_education_types = Column(String(255))
    applicable_grades = Column(String(255))
    applicable_study_lengths = Column(String(255))
    applicable_departments = Column(String(255))
    applicable_majors = Column(String(255))
    specific_students = Column(Text)
    trigger_condition = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class WarningContentSetting(Base):
    __tablename__ = "warning_content_settings"

    id = Column(Integer, primary_key=True, index=True)
    setting_key = Column(String(50), unique=True, nullable=False)
    setting_name = Column(String(100), nullable=False)
    description = Column(Text)
    is_auto_feedback_progress = Column(Boolean, default=False)
    is_auto_remind_graduation = Column(Boolean, default=False)
    is_auto_remind_thesis = Column(Boolean, default=False)
    is_auto_remind_training_plan = Column(Boolean, default=False)
    is_auto_check_training_plan = Column(Boolean, default=False)
    is_auto_check_courses = Column(Boolean, default=False)
    is_auto_check_study_period = Column(Boolean, default=False)
    remind_days_before = Column(Integer, default=30)
    check_frequency = Column(String(20), default="daily")
    is_enabled = Column(Boolean, default=True)
    updated_by = Column(Integer, ForeignKey("users.id"))
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class WarningRecord(Base):
    __tablename__ = "warning_records"

    id = Column(Integer, primary_key=True, index=True)
    warning_item_id = Column(Integer, ForeignKey("warning_items.id"))
    student_id = Column(Integer, ForeignKey("students.id"))
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String(50))
    send_method = Column(String(20), default="system")
    send_time = Column(DateTime, default=func.now())
    is_read = Column(Boolean, default=False)
    read_time = Column(DateTime)
    send_count = Column(Integer, default=1)
    status = Column(String(20), default="待处理")
    handler_id = Column(Integer, ForeignKey("users.id"))
    handle_time = Column(DateTime)
    handle_note = Column(Text)
    created_at = Column(DateTime, default=func.now())

    warning_item = relationship("WarningItem")
    student = relationship("Student")
    handler = relationship("User")


class ProgressProcess(Base):
    __tablename__ = "progress_processes"

    id = Column(Integer, primary_key=True, index=True)
    process_type = Column(String(50), nullable=False)
    process_name = Column(String(100), nullable=False)
    student_id = Column(Integer, ForeignKey("students.id"))
    current_stage = Column(String(100))
    status = Column(String(20), default="进行中")
    start_time = Column(DateTime)
    expected_end_time = Column(DateTime)
    actual_end_time = Column(DateTime)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    student = relationship("Student")


class ProgressStage(Base):
    __tablename__ = "progress_stages"

    id = Column(Integer, primary_key=True, index=True)
    process_id = Column(Integer, ForeignKey("progress_processes.id"))
    stage_name = Column(String(100), nullable=False)
    stage_order = Column(Integer, nullable=False)
    handler_id = Column(Integer, ForeignKey("users.id"))
    handler_name = Column(String(50))
    status = Column(String(20), default="待处理")
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    note = Column(Text)
    attachment_url = Column(String(255))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    process = relationship("ProgressProcess")
    handler = relationship("User")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(20), unique=True, nullable=False)
    course_name = Column(String(100), nullable=False)
    credit = Column(Float, nullable=False)
    course_type = Column(String(50))
    department = Column(String(100))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())


class StudentCourse(Base):
    __tablename__ = "student_courses"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    semester = Column(String(20))
    score = Column(Float)
    is_passed = Column(Boolean)
    study_year = Column(String(20))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    student = relationship("Student")
    course = relationship("Course")


class TrainingPlan(Base):
    __tablename__ = "training_plans"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    plan_name = Column(String(100), nullable=False)
    plan_content = Column(Text)
    status = Column(String(20), default="待提交")
    submitted_at = Column(DateTime)
    reviewed_by = Column(Integer, ForeignKey("users.id"))
    reviewed_at = Column(DateTime)
    review_note = Column(Text)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    student = relationship("Student")
    reviewer = relationship("User")
