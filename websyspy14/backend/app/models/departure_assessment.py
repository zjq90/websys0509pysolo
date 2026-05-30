from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from app.database import Base


class DepartureAssessment(Base):
    __tablename__ = "departure_assessments"

    id = Column(Integer, primary_key=True, index=True)
    task_name = Column(String(200), nullable=False)
    assessment_date = Column(String(20), default="")
    location = Column(String(200), default="")
    participant_count = Column(Integer, default=0)
    completion_status = Column(String(20), default="pending")
    assessment_type = Column(String(50), default="")
    target_type = Column(String(50), default="")
    description = Column(Text, default="")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())


class DepartureAssessmentMember(Base):
    __tablename__ = "departure_assessment_members"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey("departure_assessments.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user_name = Column(String(50), default="")
    target_status = Column(String(50), default="")
