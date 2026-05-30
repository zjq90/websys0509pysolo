from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(100), nullable=False)
    name = Column(String(50), nullable=False)
    role = Column(String(20), nullable=False, default="postdoc")
    department = Column(String(100), default="")
    phone = Column(String(20), default="")
    email = Column(String(100), default="")
    created_at = Column(DateTime, server_default=func.now())
