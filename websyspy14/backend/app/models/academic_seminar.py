from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from app.database import Base


class AcademicSeminar(Base):
    __tablename__ = "academic_seminars"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(200), nullable=False)
    speaker = Column(String(50), default="")
    speaker_unit = Column(String(100), default="")
    seminar_date = Column(String(20), default="")
    location = Column(String(200), default="")
    content = Column(Text, default="")
    status = Column(String(20), default="not_started")
    approval_status = Column(String(20), default="pending")
    reviewer = Column(String(50), default="")
    review_comment = Column(Text, default="")
    review_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
