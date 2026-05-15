from sqlalchemy import Column, Integer, String, Float, Date, Text, ForeignKey, DateTime, Boolean, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from database import Base


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    STUDENT = "student"
    TEACHER = "teacher"
    DEPARTMENT_ADMIN = "department_admin"


class ThesisStatus(str, enum.Enum):
    DRAFT = "draft"
    PROPOSAL_SUBMITTED = "proposal_submitted"
    PROPOSAL_APPROVED = "proposal_approved"
    PROPOSAL_REJECTED = "proposal_rejected"
    MIDTERM_SUBMITTED = "midterm_submitted"
    MIDTERM_PASSED = "midterm_passed"
    MIDTERM_FAILED = "midterm_failed"
    COMPLETED = "completed"


class GradeStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PUBLISHED = "published"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.STUDENT, nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, default=True)

    student = relationship("Student", back_populates="user", uselist=False)
    teacher = relationship("Teacher", back_populates="user", uselist=False)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    students = relationship("Student", back_populates="department")
    teachers = relationship("Teacher", back_populates="department")
    training_programs = relationship("TrainingProgram", back_populates="department")


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    teacher_no = Column(String(20), unique=True, nullable=False)
    title = Column(String(50))
    research_area = Column(String(200))

    user = relationship("User", back_populates="teacher")
    department = relationship("Department", back_populates="teachers")
    students = relationship("Student", back_populates="supervisor")
    evaluations = relationship("Evaluation", back_populates="teacher")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    student_no = Column(String(20), unique=True, nullable=False)
    supervisor_id = Column(Integer, ForeignKey("teachers.id"))
    grade = Column(String(20), nullable=False)
    major = Column(String(100), nullable=False)
    research_direction = Column(String(200))
    enrollment_date = Column(Date)
    expected_graduation_date = Column(Date)
    is_joint_training = Column(Boolean, default=False)
    joint_training_unit = Column(String(200))

    user = relationship("User", back_populates="student")
    department = relationship("Department", back_populates="students")
    supervisor = relationship("Teacher", back_populates="students")
    personal_plan = relationship("PersonalPlan", back_populates="student", uselist=False)
    grades = relationship("Grade", back_populates="student")
    thesis = relationship("Thesis", back_populates="student", uselist=False)
    joint_training_records = relationship("JointTrainingRecord", back_populates="student")


class TrainingProgram(Base):
    __tablename__ = "training_programs"

    id = Column(Integer, primary_key=True, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    name = Column(String(200), nullable=False)
    major = Column(String(100), nullable=False)
    grade = Column(String(20), nullable=False)
    total_credits_required = Column(Float, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)

    department = relationship("Department", back_populates="training_programs")
    courses = relationship("TrainingProgramCourse", back_populates="training_program")


class TrainingProgramCourse(Base):
    __tablename__ = "training_program_courses"

    id = Column(Integer, primary_key=True, index=True)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    course_type = Column(String(50), nullable=False)
    is_required = Column(Boolean, default=True)

    training_program = relationship("TrainingProgram", back_populates="courses")
    course = relationship("Course")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    credits = Column(Float, nullable=False)
    hours = Column(Integer)
    course_type = Column(String(50), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    grades = relationship("Grade", back_populates="course")


class PersonalPlan(Base):
    __tablename__ = "personal_plans"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True, nullable=False)
    training_program_id = Column(Integer, ForeignKey("training_programs.id"), nullable=False)
    status = Column(String(50), default="draft")
    submitted_at = Column(DateTime(timezone=True))
    approved_at = Column(DateTime(timezone=True))
    supervisor_comment = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="personal_plan")
    training_program = relationship("TrainingProgram")
    courses = relationship("PersonalPlanCourse", back_populates="personal_plan")


class PersonalPlanCourse(Base):
    __tablename__ = "personal_plan_courses"

    id = Column(Integer, primary_key=True, index=True)
    personal_plan_id = Column(Integer, ForeignKey("personal_plans.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    semester = Column(String(20), nullable=False)
    is_elective = Column(Boolean, default=False)

    personal_plan = relationship("PersonalPlan", back_populates="courses")
    course = relationship("Course")


class Grade(Base):
    __tablename__ = "grades"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    semester = Column(String(20), nullable=False)
    score = Column(Float)
    grade_level = Column(String(20))
    status = Column(Enum(GradeStatus), default=GradeStatus.PENDING)
    is_from_joint_unit = Column(Boolean, default=False)
    joint_unit_name = Column(String(200))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    confirmed_at = Column(DateTime(timezone=True))

    student = relationship("Student", back_populates="grades")
    course = relationship("Course", back_populates="grades")


class Thesis(Base):
    __tablename__ = "theses"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True, nullable=False)
    title = Column(String(500))
    status = Column(Enum(ThesisStatus), default=ThesisStatus.DRAFT)

    proposal_title = Column(String(500))
    proposal_content = Column(Text)
    proposal_submitted_at = Column(DateTime(timezone=True))
    proposal_approved_at = Column(DateTime(timezone=True))
    proposal_comment = Column(Text)

    midterm_report_content = Column(Text)
    midterm_submitted_at = Column(DateTime(timezone=True))
    midterm_review_result = Column(String(50))
    midterm_comment = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="thesis")


class JointTrainingUnit(Base):
    __tablename__ = "joint_training_units"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    code = Column(String(50), unique=True, nullable=False)
    contact_person = Column(String(50))
    contact_phone = Column(String(20))
    address = Column(String(500))
    api_endpoint = Column(String(500))
    api_key = Column(String(255))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class JointTrainingRecord(Base):
    __tablename__ = "joint_training_records"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    unit_id = Column(Integer, ForeignKey("joint_training_units.id"), nullable=False)
    start_date = Column(Date)
    end_date = Column(Date)
    status = Column(String(50), default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    student = relationship("Student", back_populates="joint_training_records")
    unit = relationship("JointTrainingUnit")


class Evaluation(Base):
    __tablename__ = "evaluations"

    id = Column(Integer, primary_key=True, index=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    semester = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    teacher = relationship("Teacher", back_populates="evaluations")
