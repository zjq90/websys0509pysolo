from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, Boolean, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50), nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    role = Column(String(20), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="user", uselist=False)
    admin = relationship("Admin", back_populates="user", uselist=False)


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    student_no = Column(String(20), unique=True, index=True, nullable=False)
    discipline_id = Column(Integer, ForeignKey("disciplines.id"))
    enrollment_date = Column(Date)
    grade = Column(String(10))
    advisor = Column(String(50))
    status = Column(String(20), default="在读")
    degree_type = Column(String(20))

    user = relationship("User", back_populates="student")
    discipline = relationship("Discipline", back_populates="students")
    thesis = relationship("Thesis", back_populates="student", uselist=False)


class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    admin_no = Column(String(20), unique=True, index=True, nullable=False)
    department = Column(String(100))
    position = Column(String(50))

    user = relationship("User", back_populates="admin")


class Discipline(Base):
    __tablename__ = "disciplines"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(20), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    type = Column(String(20), nullable=False)
    level = Column(String(20))
    is_key = Column(Boolean, default=False)
    description = Column(Text)
    college = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    students = relationship("Student", back_populates="discipline")
    theses = relationship("Thesis", back_populates="discipline")


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer, nullable=False)
    discipline_id = Column(Integer, ForeignKey("disciplines.id"))
    plan_count = Column(Integer, default=0)
    actual_count = Column(Integer, default=0)
    admitted_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Thesis(Base):
    __tablename__ = "theses"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    discipline_id = Column(Integer, ForeignKey("disciplines.id"))
    title = Column(String(200), nullable=False)
    abstract = Column(Text)
    keywords = Column(String(200))
    submission_date = Column(Date)
    status = Column(String(20), default="待评审")
    file_path = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="thesis")
    discipline = relationship("Discipline", back_populates="theses")
    reviews = relationship("ThesisReview", back_populates="thesis")


class ThesisReview(Base):
    __tablename__ = "thesis_reviews"

    id = Column(Integer, primary_key=True, index=True)
    thesis_id = Column(Integer, ForeignKey("theses.id"))
    reviewer_id = Column(Integer, ForeignKey("users.id"))
    reviewer_name = Column(String(50))
    score = Column(Float)
    comment = Column(Text)
    review_date = Column(Date)
    status = Column(String(20), default="待评审")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    thesis = relationship("Thesis", back_populates="reviews")


class Graduation(Base):
    __tablename__ = "graduations"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    student_name = Column(String(50))
    student_no = Column(String(20))
    graduation_date = Column(Date)
    degree_date = Column(Date)
    degree_certificate_no = Column(String(50))
    graduation_certificate_no = Column(String(50))
    status = Column(String(20), default="待审核")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
