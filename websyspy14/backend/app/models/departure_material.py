from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from app.database import Base


class DepartureMaterial(Base):
    __tablename__ = "departure_materials"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    research_achievements = Column(Text, default="")
    papers = Column(Text, default="")
    research_report = Column(Text, default="")
    other_materials = Column(Text, default="")
    status = Column(String(20), default="pending")
    result_level = Column(String(20), default="")
    review_result = Column(String(50), default="")
    review_comment = Column(Text, default="")
    reviewer = Column(String(50), default="")
    review_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
