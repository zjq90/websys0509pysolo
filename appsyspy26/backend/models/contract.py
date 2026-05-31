from sqlalchemy import Column, Integer, String, Float, DateTime, Date, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from backend.database import Base


class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
    tenant_id = Column(Integer, ForeignKey("tenants.id"), nullable=False)
    contract_number = Column(String(50), unique=True, index=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    monthly_rent = Column(Float, nullable=False)
    deposit_amount = Column(Float, default=0)
    payment_cycle = Column(String(20), default="monthly")
    rent_increase_rate = Column(Float, default=0)
    rent_increase_cycle = Column(String(20), default="yearly")
    is_active = Column(Boolean, default=True)
    contract_image = Column(String(255))
    terms = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    property = relationship("Property", back_populates="contracts")
    tenant = relationship("Tenant", back_populates="contracts")
    rent_settings = relationship("RentSetting", back_populates="contract", cascade="all, delete-orphan")
    bills = relationship("Bill", back_populates="contract")
