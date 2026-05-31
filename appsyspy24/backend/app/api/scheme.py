from flask import Blueprint, request, jsonify
from app import db
from app.models.models import LoanScheme, RepaymentRecord
from app.calculators.loan_calculator import (
    calc_equal_installment, calc_equal_principal,
    calc_combination_loan, generate_repayment_calendar
)
from datetime import datetime

scheme_bp = Blueprint('scheme', __name__)


@scheme_bp.route('/', methods=['GET'])
def list_schemes():
    schemes = LoanScheme.query.order_by(LoanScheme.created_at.desc()).all()
    result = []
    for s in schemes:
        result.append({
            'id': s.id,
            'name': s.name,
            'loan_type': s.loan_type,
            'repayment_method': s.repayment_method,
            'repayment_cycle': s.repayment_cycle,
            'total_amount': s.total_amount,
            'commercial_amount': s.commercial_amount,
            'fund_amount': s.fund_amount,
            'commercial_rate': s.commercial_rate,
            'fund_rate': s.fund_rate,
            'loan_years': s.loan_years,
            'start_date': s.start_date.strftime('%Y-%m-%d') if s.start_date else None,
            'created_at': s.created_at.strftime('%Y-%m-%d %H:%M:%S') if s.created_at else None
        })
    return jsonify(result)


@scheme_bp.route('/', methods=['POST'])
def create_scheme():
    data = request.get_json()
    scheme = LoanScheme(
        name=data.get('name', '未命名方案'),
        loan_type=data.get('loan_type', 'commercial'),
        repayment_method=data.get('repayment_method', 'equal_installment'),
        repayment_cycle=data.get('repayment_cycle', 'monthly'),
        total_amount=data.get('total_amount', 0),
        commercial_amount=data.get('commercial_amount', 0),
        fund_amount=data.get('fund_amount', 0),
        commercial_rate=data.get('commercial_rate', 3.6),
        fund_rate=data.get('fund_rate', 3.325),
        loan_years=data.get('loan_years', 30),
        start_date=datetime.strptime(data.get('start_date', datetime.now().strftime('%Y-%m-%d')), '%Y-%m-%d').date()
    )
    db.session.add(scheme)
    db.session.commit()

    _generate_repayment_records(scheme)

    return jsonify({'id': scheme.id, 'message': '方案创建成功'}), 201


@scheme_bp.route('/<int:scheme_id>', methods=['GET'])
def get_scheme(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    months = scheme.loan_years * 12

    if scheme.loan_type == 'combination':
        _, schedule = calc_combination_loan(
            scheme.commercial_amount, scheme.commercial_rate / 100,
            scheme.fund_amount, scheme.fund_rate / 100,
            months, scheme.repayment_method, scheme.repayment_cycle
        )
    else:
        rate = scheme.commercial_rate / 100 if scheme.loan_type == 'commercial' else scheme.fund_rate / 100
        calc_func = calc_equal_installment if scheme.repayment_method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(scheme.total_amount, rate, months, scheme.repayment_cycle)

    total_interest = sum(s['interest'] for s in schedule)
    total_payment = sum(s['total_payment'] for s in schedule)
    monthly_payment = schedule[0]['total_payment'] if schedule else 0

    calendar = generate_repayment_calendar(schedule, scheme.start_date)

    return jsonify({
        'id': scheme.id,
        'name': scheme.name,
        'loan_type': scheme.loan_type,
        'repayment_method': scheme.repayment_method,
        'repayment_cycle': scheme.repayment_cycle,
        'total_amount': scheme.total_amount,
        'commercial_amount': scheme.commercial_amount,
        'fund_amount': scheme.fund_amount,
        'commercial_rate': scheme.commercial_rate,
        'fund_rate': scheme.fund_rate,
        'loan_years': scheme.loan_years,
        'start_date': scheme.start_date.strftime('%Y-%m-%d'),
        'monthly_payment': monthly_payment,
        'total_payment': round(total_payment, 2),
        'total_interest': round(total_interest, 2),
        'schedule': schedule,
        'calendar': calendar
    })


@scheme_bp.route('/<int:scheme_id>', methods=['DELETE'])
def delete_scheme(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    RepaymentRecord.query.filter_by(scheme_id=scheme_id).delete()
    db.session.delete(scheme)
    db.session.commit()
    return jsonify({'message': '方案已删除'})


@scheme_bp.route('/compare', methods=['POST'])
def compare_schemes():
    data = request.get_json()
    scheme_ids = data.get('scheme_ids', [])

    if len(scheme_ids) < 2:
        return jsonify({'error': '至少需要2个方案进行对比'}), 400

    schemes_data = []
    for sid in scheme_ids:
        scheme = LoanScheme.query.get(sid)
        if not scheme:
            continue

        months = scheme.loan_years * 12
        if scheme.loan_type == 'combination':
            _, schedule = calc_combination_loan(
                scheme.commercial_amount, scheme.commercial_rate / 100,
                scheme.fund_amount, scheme.fund_rate / 100,
                months, scheme.repayment_method, scheme.repayment_cycle
            )
        else:
            rate = scheme.commercial_rate / 100 if scheme.loan_type == 'commercial' else scheme.fund_rate / 100
            calc_func = calc_equal_installment if scheme.repayment_method == 'equal_installment' else calc_equal_principal
            _, schedule = calc_func(scheme.total_amount, rate, months, scheme.repayment_cycle)

        total_interest = sum(s['interest'] for s in schedule)
        total_payment = sum(s['total_payment'] for s in schedule)

        schemes_data.append({
            'id': scheme.id,
            'name': scheme.name,
            'loan_type': scheme.loan_type,
            'repayment_method': scheme.repayment_method,
            'total_amount': scheme.total_amount,
            'loan_years': scheme.loan_years,
            'monthly_payment': schedule[0]['total_payment'] if schedule else 0,
            'total_payment': round(total_payment, 2),
            'total_interest': round(total_interest, 2),
            'principal_ratio': round(scheme.total_amount / total_payment * 100, 2) if total_payment else 0,
            'interest_ratio': round(total_interest / total_payment * 100, 2) if total_payment else 0,
            'schedule': schedule
        })

    return jsonify(schemes_data)


@scheme_bp.route('/report/<int:scheme_id>', methods=['GET'])
def scheme_report(scheme_id):
    scheme = LoanScheme.query.get_or_404(scheme_id)
    months = scheme.loan_years * 12

    if scheme.loan_type == 'combination':
        _, schedule = calc_combination_loan(
            scheme.commercial_amount, scheme.commercial_rate / 100,
            scheme.fund_amount, scheme.fund_rate / 100,
            months, scheme.repayment_method, scheme.repayment_cycle
        )
    else:
        rate = scheme.commercial_rate / 100 if scheme.loan_type == 'commercial' else scheme.fund_rate / 100
        calc_func = calc_equal_installment if scheme.repayment_method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(scheme.total_amount, rate, months, scheme.repayment_cycle)

    total_interest = sum(s['interest'] for s in schedule)
    total_payment = sum(s['total_payment'] for s in schedule)

    pie_data = {
        'principal': scheme.total_amount,
        'interest': round(total_interest, 2),
        'principal_ratio': round(scheme.total_amount / total_payment * 100, 2),
        'interest_ratio': round(total_interest / total_payment * 100, 2)
    }

    monthly_breakdown = {
        'periods': [s['period'] for s in schedule],
        'principal': [s['principal'] for s in schedule],
        'interest': [s['interest'] for s in schedule],
        'total_payment': [s['total_payment'] for s in schedule]
    }

    cumulative_data = {'periods': [], 'cumulative_principal': [], 'cumulative_interest': [], 'remaining_principal': []}
    cp, ci = 0, 0
    for s in schedule:
        cp += s['principal']
        ci += s['interest']
        cumulative_data['periods'].append(s['period'])
        cumulative_data['cumulative_principal'].append(round(cp, 2))
        cumulative_data['cumulative_interest'].append(round(ci, 2))
        cumulative_data['remaining_principal'].append(s['remaining_principal'])

    yearly_data = []
    for year in range(1, scheme.loan_years + 1):
        start_idx = (year - 1) * 12
        end_idx = year * 12
        year_items = schedule[start_idx:end_idx]
        if not year_items:
            break
        yearly_data.append({
            'year': year,
            'total_payment': round(sum(s['total_payment'] for s in year_items), 2),
            'principal': round(sum(s['principal'] for s in year_items), 2),
            'interest': round(sum(s['interest'] for s in year_items), 2),
            'remaining_principal': year_items[-1]['remaining_principal']
        })

    return jsonify({
        'pie_data': pie_data,
        'monthly_breakdown': monthly_breakdown,
        'cumulative_data': cumulative_data,
        'yearly_data': yearly_data
    })


def _generate_repayment_records(scheme):
    months = scheme.loan_years * 12

    if scheme.loan_type == 'combination':
        _, schedule = calc_combination_loan(
            scheme.commercial_amount, scheme.commercial_rate / 100,
            scheme.fund_amount, scheme.fund_rate / 100,
            months, scheme.repayment_method, scheme.repayment_cycle
        )
    else:
        rate = scheme.commercial_rate / 100 if scheme.loan_type == 'commercial' else scheme.fund_rate / 100
        calc_func = calc_equal_installment if scheme.repayment_method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(scheme.total_amount, rate, months, scheme.repayment_cycle)

    calendar = generate_repayment_calendar(schedule, scheme.start_date)

    for i, cal in enumerate(calendar):
        s = schedule[i] if i < len(schedule) else {}
        record = RepaymentRecord(
            scheme_id=scheme.id,
            period=cal['period'],
            due_date=datetime.strptime(cal['due_date'], '%Y-%m-%d').date(),
            total_payment=cal['total_payment'],
            principal=cal['principal'],
            interest=cal['interest'],
            remaining_principal=cal['remaining_principal'],
            commercial_principal=s.get('commercial_principal', 0),
            commercial_interest=s.get('commercial_interest', 0),
            fund_principal=s.get('fund_principal', 0),
            fund_interest=s.get('fund_interest', 0)
        )
        db.session.add(record)
    db.session.commit()
