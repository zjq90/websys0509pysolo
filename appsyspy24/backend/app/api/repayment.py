from flask import Blueprint, request, jsonify
from app import db
from app.models.models import LoanScheme, RepaymentRecord, ActualRepayment, RepaymentReminder
from app.calculators.loan_calculator import generate_repayment_calendar, calc_equal_installment, calc_equal_principal, calc_combination_loan
from datetime import datetime, timedelta

repayment_bp = Blueprint('repayment', __name__)


@repayment_bp.route('/calendar/<int:scheme_id>', methods=['GET'])
def repayment_calendar(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    records = RepaymentRecord.query.filter_by(scheme_id=scheme_id).order_by(RepaymentRecord.period).all()

    calendar = []
    for r in records:
        calendar.append({
            'period': r.period,
            'due_date': r.due_date.strftime('%Y-%m-%d'),
            'total_payment': r.total_payment,
            'principal': r.principal,
            'interest': r.interest,
            'remaining_principal': r.remaining_principal
        })

    return jsonify({
        'scheme_id': scheme_id,
        'scheme_name': scheme.name,
        'calendar': calendar
    })


@repayment_bp.route('/calendar/<int:scheme_id>/<int:year>', methods=['GET'])
def repayment_calendar_by_year(scheme_id, year):
    records = RepaymentRecord.query.filter_by(scheme_id=scheme_id).filter(
        db.extract('year', RepaymentRecord.due_date) == year
    ).order_by(RepaymentRecord.period).all()

    calendar = []
    for r in records:
        calendar.append({
            'period': r.period,
            'due_date': r.due_date.strftime('%Y-%m-%d'),
            'total_payment': r.total_payment,
            'principal': r.principal,
            'interest': r.interest,
            'remaining_principal': r.remaining_principal
        })

    return jsonify({'year': year, 'calendar': calendar})


@repayment_bp.route('/reminders/<int:scheme_id>', methods=['GET'])
def get_reminders(scheme_id):
    reminders = RepaymentReminder.query.filter_by(scheme_id=scheme_id).order_by(RepaymentReminder.due_date).all()
    result = []
    for r in reminders:
        result.append({
            'id': r.id,
            'remind_date': r.remind_date.strftime('%Y-%m-%d'),
            'due_date': r.due_date.strftime('%Y-%m-%d'),
            'amount': r.amount,
            'days_before': r.days_before,
            'is_sent': r.is_sent,
            'is_read': r.is_read
        })
    return jsonify(result)


@repayment_bp.route('/reminders', methods=['POST'])
def create_reminder():
    data = request.get_json()
    scheme_id = data.get('scheme_id')
    days_before = data.get('days_before', 3)

    scheme = LoanScheme.query.get_or_404(scheme_id)
    records = RepaymentRecord.query.filter_by(scheme_id=scheme_id).order_by(RepaymentRecord.period).all()

    RepaymentReminder.query.filter_by(scheme_id=scheme_id).delete()

    for r in records:
        if r.due_date >= datetime.now().date():
            remind_date = r.due_date - timedelta(days=days_before)
            reminder = RepaymentReminder(
                scheme_id=scheme_id,
                remind_date=remind_date,
                due_date=r.due_date,
                amount=r.total_payment,
                days_before=days_before
            )
            db.session.add(reminder)

    db.session.commit()
    return jsonify({'message': '提醒设置成功'})


@repayment_bp.route('/reminders/check', methods=['GET'])
def check_reminders():
    today = datetime.now().date()
    reminders = RepaymentReminder.query.filter(
        RepaymentReminder.remind_date <= today,
        RepaymentReminder.is_sent == False
    ).all()

    result = []
    for r in reminders:
        r.is_sent = True
        result.append({
            'id': r.id,
            'scheme_id': r.scheme_id,
            'due_date': r.due_date.strftime('%Y-%m-%d'),
            'amount': r.amount,
            'days_left': (r.due_date - today).days
        })

    db.session.commit()
    return jsonify(result)


@repayment_bp.route('/actual/<int:scheme_id>', methods=['GET'])
def get_actual_records(scheme_id):
    records = ActualRepayment.query.filter_by(scheme_id=scheme_id).order_by(ActualRepayment.period).all()
    result = []
    for r in records:
        result.append({
            'id': r.id,
            'period': r.period,
            'pay_date': r.pay_date.strftime('%Y-%m-%d'),
            'actual_amount': r.actual_amount,
            'actual_principal': r.actual_principal,
            'actual_interest': r.actual_interest,
            'note': r.note
        })
    return jsonify(result)


@repayment_bp.route('/actual', methods=['POST'])
def add_actual_record():
    data = request.get_json()
    record = ActualRepayment(
        scheme_id=data.get('scheme_id'),
        period=data.get('period'),
        pay_date=datetime.strptime(data.get('pay_date', datetime.now().strftime('%Y-%m-%d')), '%Y-%m-%d').date(),
        actual_amount=data.get('actual_amount', 0),
        actual_principal=data.get('actual_principal', 0),
        actual_interest=data.get('actual_interest', 0),
        note=data.get('note', '')
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'id': record.id, 'message': '还款记录已添加'}), 201


@repayment_bp.route('/actual/<int:record_id>', methods=['PUT'])
def update_actual_record(record_id):
    record = ActualRepayment.query.get_or_404(record_id)
    data = request.get_json()

    if 'actual_amount' in data:
        record.actual_amount = data['actual_amount']
    if 'actual_principal' in data:
        record.actual_principal = data['actual_principal']
    if 'actual_interest' in data:
        record.actual_interest = data['actual_interest']
    if 'pay_date' in data:
        record.pay_date = datetime.strptime(data['pay_date'], '%Y-%m-%d').date()
    if 'note' in data:
        record.note = data['note']

    db.session.commit()
    return jsonify({'message': '还款记录已更新'})


@repayment_bp.route('/progress/<int:scheme_id>', methods=['GET'])
def repayment_progress(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    records = RepaymentRecord.query.filter_by(scheme_id=scheme_id).order_by(RepaymentRecord.period).all()
    actuals = ActualRepayment.query.filter_by(scheme_id=scheme_id).order_by(ActualRepayment.period).all()

    total_periods = len(records)
    paid_periods = len(actuals)
    total_amount = scheme.total_amount
    paid_principal = sum(a.actual_principal for a in actuals)
    paid_interest = sum(a.actual_interest for a in actuals)
    remaining_principal = total_amount - paid_principal

    progress_pct = round(paid_periods / total_periods * 100, 2) if total_periods else 0

    return jsonify({
        'scheme_id': scheme_id,
        'total_periods': total_periods,
        'paid_periods': paid_periods,
        'progress_percent': progress_pct,
        'total_amount': total_amount,
        'paid_principal': round(paid_principal, 2),
        'paid_interest': round(paid_interest, 2),
        'remaining_principal': round(remaining_principal, 2)
    })


@repayment_bp.route('/recalculate/<int:scheme_id>', methods=['POST'])
def recalculate_scheme(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    data = request.get_json()

    if 'commercial_rate' in data:
        scheme.commercial_rate = data['commercial_rate']
    if 'fund_rate' in data:
        scheme.fund_rate = data['fund_rate']

    RepaymentRecord.query.filter_by(scheme_id=scheme_id).delete()

    actuals = ActualRepayment.query.filter_by(scheme_id=scheme_id).order_by(ActualRepayment.period).all()
    paid_principal = sum(a.actual_principal for a in actuals)
    remaining_principal = scheme.total_amount - paid_principal
    current_period = len(actuals)
    remaining_months = scheme.loan_years * 12 - current_period

    if remaining_months <= 0 or remaining_principal <= 0:
        db.session.commit()
        return jsonify({'message': '贷款已还清'})

    rate = scheme.commercial_rate / 100 if scheme.loan_type == 'commercial' else scheme.fund_rate / 100
    calc_func = calc_equal_installment if scheme.repayment_method == 'equal_installment' else calc_equal_principal
    _, schedule = calc_func(remaining_principal, rate, remaining_months, scheme.repayment_cycle)

    last_actual = actuals[-1] if actuals else None
    last_date = last_actual.pay_date if last_actual else scheme.start_date

    calendar = generate_repayment_calendar(schedule, last_date)

    for i, cal in enumerate(calendar):
        s = schedule[i] if i < len(schedule) else {}
        record = RepaymentRecord(
            scheme_id=scheme.id,
            period=current_period + cal['period'],
            due_date=datetime.strptime(cal['due_date'], '%Y-%m-%d').date(),
            total_payment=cal['total_payment'],
            principal=cal['principal'],
            interest=cal['interest'],
            remaining_principal=cal['remaining_principal']
        )
        db.session.add(record)

    db.session.commit()
    return jsonify({'message': '还款计划已重新计算'})
