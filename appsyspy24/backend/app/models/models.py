from app import db
from datetime import datetime


class LPRData(db.Model):
    __tablename__ = 'lpr_data'
    id = db.Column(db.Integer, primary_key=True)
    lpr_type = db.Column(db.String(20), nullable=False)
    rate = db.Column(db.Float, nullable=False)
    effective_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)


class LoanScheme(db.Model):
    __tablename__ = 'loan_scheme'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    loan_type = db.Column(db.String(20), nullable=False)
    repayment_method = db.Column(db.String(20), nullable=False)
    repayment_cycle = db.Column(db.String(10), default='monthly')
    total_amount = db.Column(db.Float, nullable=False)
    commercial_amount = db.Column(db.Float, default=0)
    fund_amount = db.Column(db.Float, default=0)
    commercial_rate = db.Column(db.Float, default=0)
    fund_rate = db.Column(db.Float, default=0)
    loan_years = db.Column(db.Integer, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    repayment_records = db.relationship('RepaymentRecord', backref='scheme', lazy=True)
    actual_records = db.relationship('ActualRepayment', backref='scheme', lazy=True)
    reminders = db.relationship('RepaymentReminder', backref='scheme', lazy=True)


class RepaymentRecord(db.Model):
    __tablename__ = 'repayment_record'
    id = db.Column(db.Integer, primary_key=True)
    scheme_id = db.Column(db.Integer, db.ForeignKey('loan_scheme.id'), nullable=False)
    period = db.Column(db.Integer, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    total_payment = db.Column(db.Float, nullable=False)
    principal = db.Column(db.Float, nullable=False)
    interest = db.Column(db.Float, nullable=False)
    remaining_principal = db.Column(db.Float, nullable=False)
    commercial_principal = db.Column(db.Float, default=0)
    commercial_interest = db.Column(db.Float, default=0)
    fund_principal = db.Column(db.Float, default=0)
    fund_interest = db.Column(db.Float, default=0)


class ActualRepayment(db.Model):
    __tablename__ = 'actual_repayment'
    id = db.Column(db.Integer, primary_key=True)
    scheme_id = db.Column(db.Integer, db.ForeignKey('loan_scheme.id'), nullable=False)
    period = db.Column(db.Integer, nullable=False)
    pay_date = db.Column(db.Date, nullable=False)
    actual_amount = db.Column(db.Float, nullable=False)
    actual_principal = db.Column(db.Float, nullable=False)
    actual_interest = db.Column(db.Float, nullable=False)
    note = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.now)


class RepaymentReminder(db.Model):
    __tablename__ = 'repayment_reminder'
    id = db.Column(db.Integer, primary_key=True)
    scheme_id = db.Column(db.Integer, db.ForeignKey('loan_scheme.id'), nullable=False)
    remind_date = db.Column(db.Date, nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    days_before = db.Column(db.Integer, default=3)
    is_sent = db.Column(db.Boolean, default=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now)


class PrepaymentSimulation(db.Model):
    __tablename__ = 'prepayment_simulation'
    id = db.Column(db.Integer, primary_key=True)
    scheme_id = db.Column(db.Integer, db.ForeignKey('loan_scheme.id'), nullable=False)
    prepay_amount = db.Column(db.Float, nullable=False)
    prepay_date = db.Column(db.Date, nullable=False)
    prepay_type = db.Column(db.String(20), default='shorten_term')
    original_total_interest = db.Column(db.Float)
    new_total_interest = db.Column(db.Float)
    saved_interest = db.Column(db.Float)
    original_term_months = db.Column(db.Integer)
    new_term_months = db.Column(db.Integer)
    saved_months = db.Column(db.Integer)
    new_monthly_payment = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.now)


class RateAdjustmentSimulation(db.Model):
    __tablename__ = 'rate_adjustment_simulation'
    id = db.Column(db.Integer, primary_key=True)
    scheme_id = db.Column(db.Integer, db.ForeignKey('loan_scheme.id'), nullable=False)
    original_rate = db.Column(db.Float, nullable=False)
    new_rate = db.Column(db.Float, nullable=False)
    adjust_date = db.Column(db.Date, nullable=False)
    original_monthly_payment = db.Column(db.Float)
    new_monthly_payment = db.Column(db.Float)
    payment_diff = db.Column(db.Float)
    original_total_interest = db.Column(db.Float)
    new_total_interest = db.Column(db.Float)
    interest_diff = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.now)


class TaxEstimation(db.Model):
    __tablename__ = 'tax_estimation'
    id = db.Column(db.Integer, primary_key=True)
    house_price = db.Column(db.Float, nullable=False)
    house_area = db.Column(db.Float, nullable=False)
    is_first_home = db.Column(db.Boolean, default=True)
    city_type = db.Column(db.String(10), default='1')
    deed_tax = db.Column(db.Float)
    deed_tax_rate = db.Column(db.Float)
    maintenance_fund = db.Column(db.Float)
    maintenance_fund_rate = db.Column(db.Float)
    other_tax = db.Column(db.Float)
    total_tax = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.now)
