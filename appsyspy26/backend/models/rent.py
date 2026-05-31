from sqlalchemy import Column, Integer, String, Float, DateTime, Date, ForeignKey, Boolean, JSON, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta

from backend.database import Base


class RentSetting(Base):
    __tablename__ = "rent_settings"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    payment_cycle = Column(String(20), default="monthly")
    due_day = Column(Integer, default=1)
    reminder_days = Column(Integer, default=3)
    rent_increase_rate = Column(Float, default=0)
    rent_increase_cycle = Column(String(20), default="yearly")
    late_fee_rate = Column(Float, default=0)
    additional_fees = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    contract = relationship("Contract", back_populates="rent_settings")


class Bill(Base):
    __tablename__ = "bills"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    bill_number = Column(String(50), unique=True, index=True)
    bill_type = Column(String(20), default="rent")
    period_start = Column(Date, nullable=False)
    period_end = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    base_rent = Column(Float, default=0)
    water_fee = Column(Float, default=0)
    electricity_fee = Column(Float, default=0)
    gas_fee = Column(Float, default=0)
    internet_fee = Column(Float, default=0)
    property_fee = Column(Float, default=0)
    other_fees = Column(Float, default=0)
    late_fee = Column(Float, default=0)
    total_amount = Column(Float, nullable=False)
    paid_amount = Column(Float, default=0)
    status = Column(String(20), default="unpaid")
    payment_method = Column(String(20))
    payment_date = Column(Date)
    payment_notes = Column(String(500))
    reminder_sent = Column(Boolean, default=False)
    last_reminder_date = Column(DateTime)
    reminder_count = Column(Integer, default=0)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    contract = relationship("Contract", back_populates="bills")
    payments = relationship("Payment", back_populates="bill", cascade="all, delete-orphan")


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    bill_id = Column(Integer, ForeignKey("bills.id"), nullable=False)
    amount = Column(Float, nullable=False)
    payment_method = Column(String(20), nullable=False)
    payment_date = Column(Date, nullable=False)
    transaction_id = Column(String(100))
    notes = Column(String(500))
    created_at = Column(DateTime, default=datetime.now)

    bill = relationship("Bill", back_populates="payments")


class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)
    reminder_type = Column(String(20), nullable=False)
    contract_id = Column(Integer, ForeignKey("contracts.id"))
    bill_id = Column(Integer, ForeignKey("bills.id"))
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    reminder_date = Column(Date, nullable=False)
    is_sent = Column(Boolean, default=False)
    sent_at = Column(DateTime)
    send_channel = Column(String(20), default="app")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)


class ReminderTemplate(Base):
    __tablename__ = "reminder_templates"

    id = Column(Integer, primary_key=True, index=True)
    template_name = Column(String(50), nullable=False)
    template_type = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    is_builtin = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
