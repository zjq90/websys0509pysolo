from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from backend.database import Base


class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String(255), nullable=False, index=True)
    house_type = Column(String(50), nullable=False)
    area = Column(Float, nullable=False)
    rent_amount = Column(Float, nullable=False)
    deposit = Column(Float, default=0)
    payment_cycle = Column(String(20), default="monthly")
    district = Column(String(100), index=True)
    building = Column(String(100))
    room_number = Column(String(50))
    appliances = Column(Text)
    notes = Column(Text)
    status = Column(String(20), default="vacant")
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    images = relationship("PropertyImage", back_populates="property", cascade="all, delete-orphan")
    contracts = relationship("Contract", back_populates="property")
    utility_readings = relationship("UtilityReading", back_populates="property")


class PropertyImage(Base):
    __tablename__ = "property_images"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
    image_type = Column(String(20), default="house")
    image_path = Column(String(255), nullable=False)
    image_name = Column(String(255))
    uploaded_at = Column(DateTime, default=datetime.now)

    property = relationship("Property", back_populates="images")
