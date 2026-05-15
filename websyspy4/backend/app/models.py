from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Float, Date, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20))
    role = Column(String(20), nullable=False)
    real_name = Column(String(50), nullable=False)
    avatar = Column(String(255))
    status = Column(String(20), default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student_profile = relationship("Student", back_populates="user", uselist=False)
    supervisor_profile = relationship("Supervisor", back_populates="user", uselist=False)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    supervisors = relationship("Supervisor", back_populates="department")
    students = relationship("Student", back_populates="department")


class Supervisor(Base):
    __tablename__ = "supervisors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    employee_id = Column(String(50), unique=True, nullable=False)
    title = Column(String(50))
    research_direction = Column(String(255))
    education_background = Column(Text)
    work_experience = Column(Text)
    achievements = Column(Text)
    max_students = Column(Integer, default=5)
    current_students = Column(Integer, default=0)
    is_selected = Column(Boolean, default=True)
    is_showcase = Column(Boolean, default=False)
    selection_status = Column(String(20), default="approved")

    user = relationship("User", back_populates="supervisor_profile")
    department = relationship("Department", back_populates="supervisors")
    evaluations = relationship("SupervisorEvaluation", back_populates="supervisor")
    trainings = relationship("SupervisorTraining", back_populates="supervisor")
    supervisions = relationship("Supervision", back_populates="supervisor")


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    student_id = Column(String(50), unique=True, nullable=False)
    grade = Column(String(20))
    major = Column(String(100))
    research_interest = Column(String(255))
    enrollment_date = Column(Date)
    is_selected = Column(Boolean, default=True)
    selection_status = Column(String(20), default="approved")

    user = relationship("User", back_populates="student_profile")
    department = relationship("Department", back_populates="students")
    supervisions = relationship("Supervision", back_populates="student")
    defenses = relationship("Defense", back_populates="student")


class SelectionSchedule(Base):
    __tablename__ = "selection_schedules"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    academic_year = Column(String(20), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    status = Column(String(20), default="pending")
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(Integer, ForeignKey("users.id"))

    selections = relationship("Selection", back_populates="schedule")


class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)
    schedule_id = Column(Integer, ForeignKey("selection_schedules.id"))
    student_id = Column(Integer, ForeignKey("students.id"))
    supervisor_id = Column(Integer, ForeignKey("supervisors.id"))
    priority = Column(Integer, default=1)
    student_status = Column(String(20), default="pending")
    supervisor_status = Column(String(20), default="pending")
    department_status = Column(String(20), default="pending")
    graduate_school_status = Column(String(20), default="pending")
    final_status = Column(String(20), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    schedule = relationship("SelectionSchedule", back_populates="selections")
    student = relationship("Student")
    supervisor = relationship("Supervisor")


class Supervision(Base):
    __tablename__ = "supervisions"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    supervisor_id = Column(Integer, ForeignKey("supervisors.id"))
    start_date = Column(Date)
    end_date = Column(Date)
    status = Column(String(20), default="active")
    supervision_type = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    student = relationship("Student", back_populates="supervisions")
    supervisor = relationship("Supervisor", back_populates="supervisions")


class SupervisorEvaluation(Base):
    __tablename__ = "supervisor_evaluations"

    id = Column(Integer, primary_key=True, index=True)
    supervisor_id = Column(Integer, ForeignKey("supervisors.id"))
    evaluator_id = Column(Integer, ForeignKey("users.id"))
    evaluation_year = Column(String(20))
    teaching_score = Column(Float)
    research_score = Column(Float)
    ethics_score = Column(Float)
    overall_score = Column(Float)
    comments = Column(Text)
    status = Column(String(20), default="draft")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    supervisor = relationship("Supervisor", back_populates="evaluations")


class SupervisorTraining(Base):
    __tablename__ = "supervisor_trainings"

    id = Column(Integer, primary_key=True, index=True)
    supervisor_id = Column(Integer, ForeignKey("supervisors.id"))
    training_name = Column(String(200), nullable=False)
    training_date = Column(Date)
    training_content = Column(Text)
    training_hours = Column(Float)
    certificate = Column(String(255))
    status = Column(String(20), default="completed")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    supervisor = relationship("Supervisor", back_populates="trainings")


class Defense(Base):
    __tablename__ = "defenses"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    defense_type = Column(String(20), nullable=False)
    thesis_title = Column(String(255), nullable=False)
    thesis_abstract = Column(Text)
    thesis_file = Column(String(255))
    application_date = Column(Date)
    defense_date = Column(Date)
    defense_location = Column(String(200))
    supervisor_opinion = Column(Text)
    supervisor_status = Column(String(20), default="pending")
    department_status = Column(String(20), default="pending")
    graduate_school_status = Column(String(20), default="pending")
    defense_result = Column(String(20))
    defense_score = Column(Float)
    committee_opinion = Column(Text)
    degree_awarded = Column(Boolean, default=False)
    status = Column(String(20), default="draft")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="defenses")
    committee_members = relationship("DefenseCommitteeMember", back_populates="defense")


class DefenseCommitteeMember(Base):
    __tablename__ = "defense_committee_members"

    id = Column(Integer, primary_key=True, index=True)
    defense_id = Column(Integer, ForeignKey("defenses.id"))
    name = Column(String(100), nullable=False)
    title = Column(String(50))
    affiliation = Column(String(200))
    is_chair = Column(Boolean, default=False)
    role = Column(String(50))

    defense = relationship("Defense", back_populates="committee_members")
