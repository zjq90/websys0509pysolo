from sqlalchemy import Column, Integer, String, Float, DateTime, Date, ForeignKey, JSON, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime

from backend.database import Base


class UtilityReading(Base):
    __tablename__ = "utility_readings"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
    contract_id = Column(Integer, ForeignKey("contracts.id"))
    reading_type = Column(String(20), nullable=False)
    current_reading = Column(Float, nullable=False)
    previous_reading = Column(Float, default=0)
    usage = Column(Float, default=0)
    reading_date = Column(Date, nullable=False)
    price_per_unit = Column(Float, default=0)
    total_cost = Column(Float, default=0)
    image_path = Column(String(255))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

    property = relationship("Property", back_populates="utility_readings")


class UtilityBill(Base):
    __tablename__ = "utility_bills"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    bill_period = Column(String(20), nullable=False)
    water_usage = Column(Float, default=0)
    water_cost = Column(Float, default=0)
    electricity_usage = Column(Float, default=0)
    electricity_cost = Column(Float, default=0)
    gas_usage = Column(Float, default=0)
    gas_cost = Column(Float, default=0)
    total_cost = Column(Float, default=0)
    split_type = Column(String(20), default="equal")
    split_count = Column(Integer, default=1)
    per_person_cost = Column(Float, default=0)
    status = Column(String(20), default="unpaid")
    image_path = Column(String(255))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)


class UtilityPrice(Base):
    __tablename__ = "utility_prices"

    id = Column(Integer, primary_key=True, index=True)
    utility_type = Column(String(20), nullable=False)
    price_name = Column(String(50), nullable=False)
    base_price = Column(Float, nullable=False)
    tiered_pricing = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
