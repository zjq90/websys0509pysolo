from sqlalchemy import Column, Integer, String, DateTime, Date
from sqlalchemy.orm import relationship
from datetime import datetime

from backend.database import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    phone = Column(String(20), nullable=False, index=True)
    id_card = Column(String(20))
    email = Column(String(100))
    emergency_contact = Column(String(100))
    emergency_phone = Column(String(20))
    move_in_date = Column(Date)
    move_out_date = Column(Date)
    work_unit = Column(String(200))
    notes = Column(String(500))
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    contracts = relationship("Contract", back_populates="tenant")
