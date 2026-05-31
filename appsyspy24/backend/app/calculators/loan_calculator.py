import math
from datetime import datetime, date
from dateutil.relativedelta import relativedelta


def calc_equal_installment(principal, annual_rate, months, cycle='monthly'):
    if annual_rate == 0:
        payment = principal / months
        schedule = []
        remaining = principal
        for i in range(1, months + 1):
            p = payment
            schedule.append({
                'period': i,
                'total_payment': round(p, 2),
                'principal': round(p, 2),
                'interest': 0,
                'remaining_principal': round(remaining - p * i, 2) if i < months else 0
            })
        return round(payment, 2), schedule

    periods_per_year = _get_periods_per_year(cycle)
    period_rate = annual_rate / periods_per_year
    total_periods = months // (12 // periods_per_year)

    if period_rate == 0:
        payment = principal / total_periods
    else:
        payment = principal * period_rate * (1 + period_rate) ** total_periods / ((1 + period_rate) ** total_periods - 1)

    schedule = []
    remaining = principal
    for i in range(1, total_periods + 1):
        interest = remaining * period_rate
        p = min(payment - interest, remaining) if payment > interest else remaining * (1 + period_rate) / ((1 + period_rate) ** (total_periods - i + 1) - 1) if i <= total_periods else remaining
        if i == total_periods:
            p = remaining
            payment_actual = remaining + interest
        else:
            p = payment - interest
            payment_actual = payment
        remaining -= p
        if remaining < 0:
            remaining = 0
        schedule.append({
            'period': i,
            'total_payment': round(payment_actual, 2),
            'principal': round(p, 2),
            'interest': round(interest, 2),
            'remaining_principal': round(remaining, 2)
        })

    return round(payment, 2), schedule


def calc_equal_principal(principal, annual_rate, months, cycle='monthly'):
    periods_per_year = _get_periods_per_year(cycle)
    period_rate = annual_rate / periods_per_year
    total_periods = months // (12 // periods_per_year)

    monthly_principal = principal / total_periods
    schedule = []
    remaining = principal

    for i in range(1, total_periods + 1):
        interest = remaining * period_rate
        p = monthly_principal
        if i == total_periods:
            p = remaining
        total_payment = p + interest
        remaining -= p
        if remaining < 0:
            remaining = 0
        schedule.append({
            'period': i,
            'total_payment': round(total_payment, 2),
            'principal': round(p, 2),
            'interest': round(interest, 2),
            'remaining_principal': round(remaining, 2)
        })

    first_payment = schedule[0]['total_payment'] if schedule else 0
    return round(first_payment, 2), schedule


def calc_combination_loan(comm_principal, comm_rate, fund_principal, fund_rate, months, method='equal_installment', cycle='monthly'):
    if method == 'equal_installment':
        comm_payment, comm_schedule = calc_equal_installment(comm_principal, comm_rate, months, cycle)
        fund_payment, fund_schedule = calc_equal_installment(fund_principal, fund_rate, months, cycle)
    else:
        comm_payment, comm_schedule = calc_equal_principal(comm_principal, comm_rate, months, cycle)
        fund_payment, fund_schedule = calc_equal_principal(fund_principal, fund_rate, months, cycle)

    total_payment = round(comm_payment + fund_payment, 2)
    combined_schedule = []
    for i in range(len(comm_schedule)):
        combined_schedule.append({
            'period': i + 1,
            'total_payment': round(comm_schedule[i]['total_payment'] + fund_schedule[i]['total_payment'], 2),
            'principal': round(comm_schedule[i]['principal'] + fund_schedule[i]['principal'], 2),
            'interest': round(comm_schedule[i]['interest'] + fund_schedule[i]['interest'], 2),
            'remaining_principal': round(comm_schedule[i]['remaining_principal'] + fund_schedule[i]['remaining_principal'], 2),
            'commercial_principal': comm_schedule[i]['principal'],
            'commercial_interest': comm_schedule[i]['interest'],
            'fund_principal': fund_schedule[i]['principal'],
            'fund_interest': fund_schedule[i]['interest'],
            'commercial_remaining': comm_schedule[i]['remaining_principal'],
            'fund_remaining': fund_schedule[i]['remaining_principal'],
        })

    return total_payment, combined_schedule


def simulate_prepayment(schedule, remaining_principal, prepay_amount, current_period, annual_rate, method='equal_installment', shorten_term=True):
    if prepay_amount >= remaining_principal:
        return {
            'new_monthly_payment': 0,
            'new_schedule': [],
            'saved_interest': 0,
            'new_term_months': 0,
            'saved_months': len(schedule) - current_period
        }

    new_principal = remaining_principal - prepay_amount
    remaining_periods = len(schedule) - current_period

    if remaining_periods <= 0:
        return None

    if shorten_term:
        if method == 'equal_installment':
            period_rate = annual_rate / 12
            if period_rate == 0:
                new_periods = int(new_principal / (schedule[current_period - 1]['total_payment'] - schedule[current_period - 1]['interest'])) if current_period <= len(schedule) else 0
            else:
                old_payment = schedule[current_period - 1]['total_payment']
                new_periods = math.log(old_payment / (old_payment - new_principal * period_rate)) / math.log(1 + period_rate)
                new_periods = math.ceil(new_periods)
            _, new_schedule = calc_equal_installment(new_principal, annual_rate, new_periods)
        else:
            _, new_schedule = calc_equal_principal(new_principal, annual_rate, remaining_periods)
            new_periods = remaining_periods
            for item in new_schedule:
                if item['remaining_principal'] <= 0:
                    new_periods = item['period']
                    new_schedule = new_schedule[:item['period']]
                    break
    else:
        new_periods = remaining_periods
        if method == 'equal_installment':
            _, new_schedule = calc_equal_installment(new_principal, annual_rate, new_periods)
        else:
            _, new_schedule = calc_equal_principal(new_principal, annual_rate, new_periods)

    original_remaining_interest = sum(s['interest'] for s in schedule[current_period - 1:])
    new_total_interest = sum(s['interest'] for s in new_schedule)
    saved_interest = original_remaining_interest - new_total_interest

    return {
        'new_monthly_payment': new_schedule[0]['total_payment'] if new_schedule else 0,
        'new_schedule': new_schedule,
        'saved_interest': round(saved_interest, 2),
        'new_term_months': new_periods,
        'saved_months': remaining_periods - new_periods,
        'original_remaining_interest': round(original_remaining_interest, 2),
        'new_total_interest': round(new_total_interest, 2)
    }


def simulate_rate_adjustment(schedule, current_period, old_rate, new_rate, remaining_principal, method='equal_installment'):
    remaining_periods = len(schedule) - current_period
    if remaining_periods <= 0:
        return None

    old_monthly = schedule[current_period - 1]['total_payment'] if current_period <= len(schedule) else 0
    original_remaining_interest = sum(s['interest'] for s in schedule[current_period - 1:])

    if method == 'equal_installment':
        _, new_schedule = calc_equal_installment(remaining_principal, new_rate, remaining_periods)
    else:
        _, new_schedule = calc_equal_principal(remaining_principal, new_rate, remaining_periods)

    new_monthly = new_schedule[0]['total_payment'] if new_schedule else 0
    new_total_interest = sum(s['interest'] for s in new_schedule)

    return {
        'original_monthly_payment': round(old_monthly, 2),
        'new_monthly_payment': round(new_monthly, 2),
        'payment_diff': round(new_monthly - old_monthly, 2),
        'original_total_interest': round(original_remaining_interest, 2),
        'new_total_interest': round(new_total_interest, 2),
        'interest_diff': round(new_total_interest - original_remaining_interest, 2),
        'new_schedule': new_schedule
    }


def reverse_rate_from_payment(monthly_payment, principal, months, method='equal_installment'):
    if method == 'equal_installment':
        low, high = 0.0, 0.3
        for _ in range(100):
            mid = (low + high) / 2
            calc_payment, _ = calc_equal_installment(principal, mid, months)
            if abs(calc_payment - monthly_payment) < 0.01:
                return round(mid * 100, 4)
            elif calc_payment < monthly_payment:
                low = mid
            else:
                high = mid
        return round((low + high) / 2 * 100, 4)
    else:
        period_rate = (monthly_payment * months - principal) / (principal * months)
        annual_rate = period_rate * 12
        return round(annual_rate * 100, 4)


def generate_repayment_calendar(schedule, start_date):
    calendar = []
    current = datetime.strptime(start_date, '%Y-%m-%d').date() if isinstance(start_date, str) else start_date
    for item in schedule:
        due_date = current + relativedelta(months=item['period'])
        calendar.append({
            'period': item['period'],
            'due_date': due_date.strftime('%Y-%m-%d'),
            'total_payment': item['total_payment'],
            'principal': item['principal'],
            'interest': item['interest'],
            'remaining_principal': item['remaining_principal']
        })
    return calendar


def _get_periods_per_year(cycle):
    mapping = {
        'monthly': 12,
        'quarterly': 4,
        'semi_annually': 2,
        'annually': 1,
    }
    return mapping.get(cycle, 12)
