from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey, Boolean, JSON, Float
from sqlalchemy.orm import relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=False)
    role = Column(String(20), nullable=False)  # admin, postdoc
    department = Column(String(100))
    postdoc_number = Column(String(50), unique=True)
    phone = Column(String(20))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    achievements = relationship("Achievement", foreign_keys="[Achievement.user_id]", back_populates="owner")
    approvals_sent = relationship("Approval", foreign_keys="[Approval.applicant_id]", back_populates="applicant")
    approvals_received = relationship("Approval", foreign_keys="[Approval.approver_id]", back_populates="approver")


class AchievementType(Base):
    __tablename__ = "achievement_types"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    fields = Column(JSON)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    achievements = relationship("Achievement", back_populates="achievement_type")


class Achievement(Base):
    __tablename__ = "achievements"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    achievement_type_id = Column(Integer, ForeignKey("achievement_types.id"), nullable=False)
    title = Column(String(255), nullable=False)
    content = Column(JSON, nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected
    approval_time = Column(DateTime)
    approver_id = Column(Integer, ForeignKey("users.id"))
    approval_comment = Column(Text)
    application_time = Column(DateTime, default=datetime.utcnow)
    is_editable = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    owner = relationship("User", back_populates="achievements", foreign_keys=[user_id])
    achievement_type = relationship("AchievementType", back_populates="achievements")
    approver = relationship("User", foreign_keys=[approver_id])


class WorkflowType(Base):
    __tablename__ = "workflow_types"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    workflows = relationship("Workflow", back_populates="workflow_type")
    applications = relationship("Application", back_populates="workflow_type")


class WorkflowStep(Base):
    __tablename__ = "workflow_steps"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"), nullable=False)
    step_order = Column(Integer, nullable=False)
    step_name = Column(String(100), nullable=False)
    approver_role = Column(String(50))
    approver_department = Column(String(100))
    is_optional = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    workflow = relationship("Workflow", back_populates="steps")


class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)
    workflow_type_id = Column(Integer, ForeignKey("workflow_types.id"), nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    is_default = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    workflow_type = relationship("WorkflowType", back_populates="workflows")
    steps = relationship("WorkflowStep", back_populates="workflow", order_by="WorkflowStep.step_order")
    applications = relationship("Application", back_populates="workflow")


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    workflow_type_id = Column(Integer, ForeignKey("workflow_types.id"), nullable=False)
    workflow_id = Column(Integer, ForeignKey("workflows.id"), nullable=False)
    title = Column(String(255), nullable=False)
    content = Column(JSON, nullable=False)
    current_step = Column(Integer, default=1)
    total_steps = Column(Integer, nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected, in_progress
    application_time = Column(DateTime, default=datetime.utcnow)
    completion_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    applicant = relationship("User", foreign_keys=[applicant_id])
    workflow_type = relationship("WorkflowType", back_populates="applications")
    workflow = relationship("Workflow", back_populates="applications")
    approval_records = relationship("ApplicationApproval", back_populates="application", order_by="ApplicationApproval.step_order")


class ApplicationApproval(Base):
    __tablename__ = "application_approvals"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"), nullable=False)
    step_order = Column(Integer, nullable=False)
    step_name = Column(String(100), nullable=False)
    approver_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String(20), default="pending")  # pending, approved, rejected
    comment = Column(Text)
    approval_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    application = relationship("Application", back_populates="approval_records")
    approver = relationship("User", foreign_keys=[approver_id])


class Approval(Base):
    __tablename__ = "approvals"

    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    approver_id = Column(Integer, ForeignKey("users.id"))
    achievement_id = Column(Integer, ForeignKey("achievements.id"))
    approval_type = Column(String(50), nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected
    comment = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    applicant = relationship("User", foreign_keys=[applicant_id], back_populates="approvals_sent")
    approver = relationship("User", foreign_keys=[approver_id], back_populates="approvals_received")
