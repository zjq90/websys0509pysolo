from sqlalchemy import Column, Integer, String, Float, DateTime, Date, ForeignKey, Text
from datetime import datetime

from backend.database import Base


class Maintenance(Base):
    __tablename__ = "maintenances"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
    contract_id = Column(Integer, ForeignKey("contracts.id"))
    tenant_id = Column(Integer, ForeignKey("tenants.id"))
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(50), default="other")
    priority = Column(String(20), default="normal")
    status = Column(String(20), default="pending")
    cost = Column(Float, default=0)
    cost_bearer = Column(String(20), default="landlord")
    report_date = Column(Date, nullable=False)
    scheduled_date = Column(Date)
    completed_date = Column(Date)
    handler = Column(String(100))
    handler_phone = Column(String(20))
    resolution = Column(Text)
    image_paths = Column(String(500))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class Memo(Base):
    __tablename__ = "memos"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"))
    tenant_id = Column(Integer, ForeignKey("tenants.id"))
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    memo_type = Column(String(20), default="note")
    reminder_date = Column(Date)
    is_reminder = Column(Integer, default=0)
    is_completed = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class Communication(Base):
    __tablename__ = "communications"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=False)
    contract_id = Column(Integer, ForeignKey("contracts.id"))
    comm_type = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    direction = Column(String(10), default="sent")
    comm_date = Column(DateTime, default=datetime.now)
    created_at = Column(DateTime, default=datetime.now)
