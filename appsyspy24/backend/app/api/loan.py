from flask import Blueprint, request, jsonify
from app.calculators.loan_calculator import (
    calc_equal_installment, calc_equal_principal,
    calc_combination_loan, simulate_prepayment,
    simulate_rate_adjustment, reverse_rate_from_payment
)
from app.utils.lpr_helper import get_latest_lpr, get_all_latest_lpr
from app.models.models import PrepaymentSimulation, RateAdjustmentSimulation, LoanScheme
from app import db
from datetime import datetime

loan_bp = Blueprint('loan', __name__)


@loan_bp.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    loan_type = data.get('loan_type', 'commercial')
    method = data.get('repayment_method', 'equal_installment')
    cycle = data.get('repayment_cycle', 'monthly')
    total_amount = data.get('total_amount', 0)
    annual_rate = data.get('annual_rate')
    loan_years = data.get('loan_years', 30)

    if annual_rate is None:
        if loan_type == 'commercial':
            lpr_type = '5y' if loan_years > 5 else '1y'
            annual_rate = get_latest_lpr(lpr_type)
            if annual_rate is None:
                annual_rate = 3.6
            annual_rate = annual_rate / 100
        elif loan_type == 'fund':
            fund_type = 'fund_1_5' if loan_years <= 5 else 'fund_5_plus'
            annual_rate = get_latest_lpr(fund_type)
            if annual_rate is None:
                annual_rate = 3.325
            annual_rate = annual_rate / 100
        else:
            annual_rate = 3.6 / 100

    months = loan_years * 12

    if loan_type == 'combination':
        comm_amount = data.get('commercial_amount', 0)
        comm_rate = data.get('commercial_rate')
        fund_amount = data.get('fund_amount', 0)
        fund_rate = data.get('fund_rate')

        if comm_rate is None:
            lpr_type = '5y' if loan_years > 5 else '1y'
            comm_rate = get_latest_lpr(lpr_type)
            comm_rate = (comm_rate if comm_rate else 3.6) / 100

        if fund_rate is None:
            fund_type = 'fund_1_5' if loan_years <= 5 else 'fund_5_plus'
            fund_rate = get_latest_lpr(fund_type)
            fund_rate = (fund_rate if fund_rate else 3.325) / 100

        monthly_payment, schedule = calc_combination_loan(
            comm_amount, comm_rate, fund_amount, fund_rate, months, method, cycle
        )
        total_interest = sum(s['interest'] for s in schedule)
        total_payment = sum(s['total_payment'] for s in schedule)
    else:
        calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
        monthly_payment, schedule = calc_func(total_amount, annual_rate, months, cycle)
        total_interest = sum(s['interest'] for s in schedule)
        total_payment = sum(s['total_payment'] for s in schedule)

    return jsonify({
        'monthly_payment': monthly_payment,
        'total_payment': round(total_payment, 2),
        'total_interest': round(total_interest, 2),
        'loan_type': loan_type,
        'repayment_method': method,
        'annual_rate': annual_rate,
        'loan_years': loan_years,
        'schedule': schedule
    })


@loan_bp.route('/prepayment', methods=['POST'])
def prepayment():
    data = request.get_json()
    scheme_id = data.get('scheme_id')
    prepay_amount = data.get('prepay_amount', 0)
    prepay_date = data.get('prepay_date')
    current_period = data.get('current_period', 1)
    shorten_term = data.get('shorten_term', True)

    scheme = LoanScheme.query.get(scheme_id) if scheme_id else None

    if scheme:
        remaining_principal = data.get('remaining_principal', 0)
        annual_rate = scheme.commercial_rate / 100 if scheme.commercial_rate else 0.036
        method = scheme.repayment_method
        months = scheme.loan_years * 12

        calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(scheme.total_amount, annual_rate, months)

        remaining_principal = schedule[current_period - 1]['remaining_principal'] if current_period <= len(schedule) else remaining_principal
    else:
        remaining_principal = data.get('remaining_principal', 0)
        annual_rate = data.get('annual_rate', 0.036)
        method = data.get('repayment_method', 'equal_installment')
        months = data.get('loan_years', 30) * 12
        total_amount = data.get('total_amount', 0)

        calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(total_amount, annual_rate, months)

    result = simulate_prepayment(
        schedule, remaining_principal, prepay_amount,
        current_period, annual_rate, method, shorten_term
    )

    if result is None:
        return jsonify({'error': '无法计算提前还款'}), 400

    if scheme_id:
        sim = PrepaymentSimulation(
            scheme_id=scheme_id,
            prepay_amount=prepay_amount,
            prepay_date=datetime.strptime(prepay_date, '%Y-%m-%d').date() if prepay_date else datetime.now().date(),
            prepay_type='shorten_term' if shorten_term else 'reduce_payment',
            original_total_interest=result.get('original_remaining_interest', 0),
            new_total_interest=result.get('new_total_interest', 0),
            saved_interest=result['saved_interest'],
            original_term_months=months - current_period + 1,
            new_term_months=result['new_term_months'],
            saved_months=result['saved_months'],
            new_monthly_payment=result['new_monthly_payment']
        )
        db.session.add(sim)
        db.session.commit()

    return jsonify(result)


@loan_bp.route('/rate_adjust', methods=['POST'])
def rate_adjust():
    data = request.get_json()
    scheme_id = data.get('scheme_id')
    current_period = data.get('current_period', 1)
    new_rate = data.get('new_rate', 0.036)

    if scheme_id:
        scheme = LoanScheme.query.get(scheme_id)
        if not scheme:
            return jsonify({'error': '方案不存在'}), 404
        old_rate = scheme.commercial_rate / 100 if scheme.commercial_rate else 0.036
        method = scheme.repayment_method
        months = scheme.loan_years * 12
        calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(scheme.total_amount, old_rate, months)
        remaining_principal = schedule[current_period - 1]['remaining_principal'] if current_period <= len(schedule) else 0
    else:
        old_rate = data.get('old_rate', 0.036)
        remaining_principal = data.get('remaining_principal', 0)
        method = data.get('repayment_method', 'equal_installment')
        months = data.get('total_months', 360)
        total_amount = data.get('total_amount', 0)
        calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
        _, schedule = calc_func(total_amount, old_rate, months)

    result = simulate_rate_adjustment(
        schedule, current_period, old_rate, new_rate,
        remaining_principal, method
    )

    if result is None:
        return jsonify({'error': '无法计算利率调整'}), 400

    if scheme_id:
        sim = RateAdjustmentSimulation(
            scheme_id=scheme_id,
            original_rate=old_rate,
            new_rate=new_rate,
            adjust_date=datetime.now().date(),
            original_monthly_payment=result['original_monthly_payment'],
            new_monthly_payment=result['new_monthly_payment'],
            payment_diff=result['payment_diff'],
            original_total_interest=result['original_total_interest'],
            new_total_interest=result['new_total_interest'],
            interest_diff=result['interest_diff']
        )
        db.session.add(sim)
        db.session.commit()

    return jsonify(result)


@loan_bp.route('/reverse_rate', methods=['POST'])
def reverse_rate():
    data = request.get_json()
    monthly_payment = data.get('monthly_payment', 0)
    principal = data.get('principal', 0)
    months = data.get('months', 360)
    method = data.get('repayment_method', 'equal_installment')

    annual_rate_pct = reverse_rate_from_payment(monthly_payment, principal, months, method)
    return jsonify({
        'annual_rate_percent': annual_rate_pct,
        'annual_rate_decimal': round(annual_rate_pct / 100, 6)
    })


@loan_bp.route('/summary', methods=['POST'])
def loan_summary():
    data = request.get_json()
    total_amount = data.get('total_amount', 0)
    annual_rate = data.get('annual_rate', 0.036)
    loan_years = data.get('loan_years', 30)
    method = data.get('repayment_method', 'equal_installment')

    months = loan_years * 12
    calc_func = calc_equal_installment if method == 'equal_installment' else calc_equal_principal
    monthly_payment, schedule = calc_func(total_amount, annual_rate, months)

    total_interest = sum(s['interest'] for s in schedule)
    total_payment = sum(s['total_payment'] for s in schedule)
    principal_ratio = round(total_amount / total_payment * 100, 2) if total_payment else 0
    interest_ratio = round(total_interest / total_payment * 100, 2) if total_payment else 0

    yearly_summary = []
    for year in range(1, loan_years + 1):
        start_idx = (year - 1) * 12
        end_idx = year * 12
        year_data = schedule[start_idx:end_idx]
        if not year_data:
            break
        yearly_summary.append({
            'year': year,
            'total_payment': round(sum(s['total_payment'] for s in year_data), 2),
            'principal': round(sum(s['principal'] for s in year_data), 2),
            'interest': round(sum(s['interest'] for s in year_data), 2),
            'remaining_principal': year_data[-1]['remaining_principal']
        })

    cumulative_principal = []
    cumulative_interest = []
    cp = 0
    ci = 0
    for s in schedule:
        cp += s['principal']
        ci += s['interest']
        cumulative_principal.append(round(cp, 2))
        cumulative_interest.append(round(ci, 2))

    return jsonify({
        'monthly_payment': monthly_payment,
        'total_payment': round(total_payment, 2),
        'total_interest': round(total_interest, 2),
        'principal_ratio': principal_ratio,
        'interest_ratio': interest_ratio,
        'yearly_summary': yearly_summary,
        'cumulative_principal': cumulative_principal,
        'cumulative_interest': cumulative_interest,
        'schedule': schedule
    })
