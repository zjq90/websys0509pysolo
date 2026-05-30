from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey, Text, Float, JSON
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50), nullable=False)
    email = Column(String(100))
    phone = Column(String(20))
    role = Column(String(20), nullable=False)  # admin, advisor, student
    employee_id = Column(String(50), unique=True, index=True)  # 工号/学号
    gender = Column(String(10))
    id_card = Column(String(20))
    department = Column(String(100))
    title = Column(String(50))  # 职称
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    advisor_profile = relationship("AdvisorProfile", back_populates="user", uselist=False)
    student_profile = relationship("StudentProfile", back_populates="user", uselist=False)
    notifications = relationship("Notification", back_populates="user", foreign_keys="Notification.user_id")
    advisor_qualifications = relationship("AdvisorQualification", back_populates="applicant", foreign_keys="AdvisorQualification.applicant_id")
    recruitments = relationship("RecruitmentApplication", back_populates="advisor", foreign_keys="RecruitmentApplication.advisor_id")
    sent_notifications = relationship("Notification", back_populates="sender", foreign_keys="Notification.sender_id")


class AdvisorProfile(Base):
    __tablename__ = "advisor_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    department = Column(String(100))  # 科室
    discipline = Column(String(100))  # 学科
    research_area = Column(String(200))  # 研究方向
    mobile_station = Column(String(100))  # 合作流动站单位
    workstation = Column(String(100))  # 工作站
    title_level = Column(String(50))  # 职称级别
    qualifications = Column(JSON)  # 资质信息
    is_in_library = Column(Boolean, default=False)  # 是否已入导师库
    recruitment_status = Column(String(20), default="inactive")  # 招录状态: active, inactive, suspended
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="advisor_profile")


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    education = Column(String(50))  # 学历
    degree = Column(String(50))  # 学位
    graduation_school = Column(String(100))  # 毕业院校
    graduation_major = Column(String(100))  # 毕业专业
    graduation_date = Column(Date)
    research_achievements = Column(JSON)  # 科研成果
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="student_profile")


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    code = Column(String(50), unique=True)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class Discipline(Base):
    __tablename__ = "disciplines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    code = Column(String(50), unique=True)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class MobileStation(Base):
    __tablename__ = "mobile_stations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    code = Column(String(50), unique=True)
    type = Column(String(20), default="station")  # station(工作站), mobile(流动站)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class RecruitmentSetting(Base):
    __tablename__ = "recruitment_settings"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    advisor_application_start = Column(DateTime, nullable=False)
    advisor_application_end = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AdvisorQualification(Base):
    __tablename__ = "advisor_qualifications"

    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String(20), default="mobile")  # mobile(流动站), workstation(工作站)
    department = Column(String(100))
    discipline = Column(String(100))
    research_area = Column(String(200))
    mobile_station = Column(String(100))
    workstation = Column(String(100))
    title = Column(String(50))
    qualifications = Column(JSON)
    status = Column(String(20), default="pending")  # pending, approved, rejected, returned
    year = Column(Integer, nullable=False)
    reject_reason = Column(Text)
    approver_id = Column(Integer, ForeignKey("users.id"))
    approved_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    applicant = relationship("User", back_populates="advisor_qualifications", foreign_keys=[applicant_id])


class RecruitmentApplication(Base):
    __tablename__ = "recruitment_applications"

    id = Column(Integer, primary_key=True, index=True)
    advisor_id = Column(Integer, ForeignKey("users.id"))
    qualification_id = Column(Integer, ForeignKey("advisor_qualifications.id"))
    type = Column(String(20), default="mobile")  # mobile, workstation
    planned_quota = Column(Integer, default=1)
    research_projects = Column(JSON)  # 科研项目和课题
    recruitment_requirements = Column(Text)  # 招录要求
    status = Column(String(20), default="pending")  # pending, approved, rejected, returned
    year = Column(Integer, nullable=False)
    reject_reason = Column(Text)
    approver_id = Column(Integer, ForeignKey("users.id"))
    approved_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    advisor = relationship("User", back_populates="recruitments", foreign_keys=[advisor_id])
    qualification = relationship("AdvisorQualification")
    plan_advisors = relationship("PlanAdvisor", back_populates="recruitment")


class RecruitmentPlan(Base):
    __tablename__ = "recruitment_plans"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(20), nullable=False)  # mobile, workstation
    year = Column(Integer, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    is_published = Column(Boolean, default=False)
    published_at = Column(DateTime)
    description = Column(Text)
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    plan_advisors = relationship("PlanAdvisor", back_populates="plan", cascade="all, delete-orphan")


class PlanAdvisor(Base):
    __tablename__ = "plan_advisors"

    id = Column(Integer, primary_key=True, index=True)
    plan_id = Column(Integer, ForeignKey("recruitment_plans.id"))
    recruitment_id = Column(Integer, ForeignKey("recruitment_applications.id"))
    planned_quota = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

    plan = relationship("RecruitmentPlan", back_populates="plan_advisors")
    recruitment = relationship("RecruitmentApplication", back_populates="plan_advisors")


class ApprovalProcess(Base):
    __tablename__ = "approval_processes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    stages = Column(JSON, nullable=False)  # 审批阶段配置
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    plan_id = Column(Integer, ForeignKey("recruitment_plans.id"))
    recruitment_id = Column(Integer, ForeignKey("recruitment_applications.id"))
    advisor_id = Column(Integer, ForeignKey("users.id"))
    year = Column(Integer, nullable=False)
    status = Column(String(20), default="pending")  # pending, reviewing, interview, final_review, pre_admitted, admitted, rejected
    current_stage = Column(String(50), default="资料初审")
    basic_info = Column(JSON)
    research_achievements = Column(JSON)
    scores = Column(JSON)
    final_decision = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    student = relationship("User", foreign_keys=[student_id])
    advisor = relationship("User", foreign_keys=[advisor_id])
    plan = relationship("RecruitmentPlan")
    recruitment = relationship("RecruitmentApplication")
    attachments = relationship("ApplicationAttachment", back_populates="application", cascade="all, delete-orphan")
    approval_records = relationship("ApprovalRecord", back_populates="application", cascade="all, delete-orphan")


class ApplicationAttachment(Base):
    __tablename__ = "application_attachments"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"))
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer)
    file_type = Column(String(50))
    category = Column(String(50))  # 材料类别
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    application = relationship("Application", back_populates="attachments")


class ApprovalRecord(Base):
    __tablename__ = "approval_records"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"))
    stage = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False)  # approved, rejected, pending
    comment = Column(Text)
    approver_id = Column(Integer, ForeignKey("users.id"))
    approved_at = Column(DateTime, default=datetime.utcnow)

    application = relationship("Application", back_populates="approval_records")
    approver = relationship("User", foreign_keys=[approver_id])


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    sender_id = Column(Integer, ForeignKey("users.id"))
    type = Column(String(50), nullable=False)  # approval_status, system, reminder
    title = Column(String(200), nullable=False)
    content = Column(Text)
    is_read = Column(Boolean, default=False)
    related_type = Column(String(50))
    related_id = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="notifications", foreign_keys=[user_id])
    sender = relationship("User", back_populates="sent_notifications", foreign_keys=[sender_id])
