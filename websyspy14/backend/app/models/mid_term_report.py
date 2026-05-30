from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from app.database import Base


class MidTermReport(Base):
    __tablename__ = "mid_term_reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    research_progress = Column(Text, default="")
    achievements = Column(Text, default="")
    problems = Column(Text, default="")
    next_plan = Column(Text, default="")
    materials = Column(Text, default="")
    expert_name = Column(String(50), default="")
    expert_title = Column(String(50), default="")
    expert_unit = Column(String(100), default="")
    expert_contact = Column(String(50), default="")
    status = Column(String(20), default="pending")
    result_level = Column(String(20), default="")
    review_result = Column(String(50), default="")
    review_comment = Column(Text, default="")
    reviewer = Column(String(50), default="")
    review_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
