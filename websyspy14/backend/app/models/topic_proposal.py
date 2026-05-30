from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from app.database import Base


class TopicProposal(Base):
    __tablename__ = "topic_proposals"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    research_field = Column(String(100), default="")
    research_content = Column(Text, default="")
    expected_outcome = Column(Text, default="")
    materials = Column(Text, default="")
    expert_name = Column(String(50), default="")
    expert_title = Column(String(50), default="")
    expert_unit = Column(String(100), default="")
    expert_contact = Column(String(50), default="")
    status = Column(String(20), default="pending")
    review_result = Column(String(50), default="")
    review_comment = Column(Text, default="")
    reviewer = Column(String(50), default="")
    review_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
