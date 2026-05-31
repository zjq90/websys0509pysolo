import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models.models import LoanScheme, RepaymentRecord, ActualRepayment, RepaymentReminder, LPRData
from app.calculators.loan_calculator import calc_equal_installment, calc_equal_principal, calc_combination_loan, generate_repayment_calendar
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    lpr_records = [
        LPRData(lpr_type='1y', rate=3.10, effective_date=datetime(2025, 1, 20).date()),
        LPRData(lpr_type='1y', rate=3.00, effective_date=datetime(2025, 5, 20).date()),
        LPRData(lpr_type='5y', rate=3.60, effective_date=datetime(2024, 10, 20).date()),
        LPRData(lpr_type='5y', rate=3.50, effective_date=datetime(2025, 5, 20).date()),
        LPRData(lpr_type='fund_1_5', rate=2.85, effective_date=datetime(2025, 1, 1).date()),
        LPRData(lpr_type='fund_5_plus', rate=3.325, effective_date=datetime(2025, 1, 1).date()),
    ]
    db.session.add_all(lpr_records)
    db.session.commit()

    scheme1 = LoanScheme(
        name='刚需首套-商业贷款',
        loan_type='commercial',
        repayment_method='equal_installment',
        repayment_cycle='monthly',
        total_amount=1500000,
        commercial_amount=1500000,
        commercial_rate=3.50,
        fund_rate=0,
        fund_amount=0,
        loan_years=30,
        start_date=datetime(2025, 1, 15).date()
    )
    scheme2 = LoanScheme(
        name='改善型-公积金贷款',
        loan_type='fund',
        repayment_method='equal_principal',
        repayment_cycle='monthly',
        total_amount=800000,
        commercial_amount=0,
        commercial_rate=0,
        fund_rate=3.325,
        fund_amount=800000,
        loan_years=25,
        start_date=datetime(2025, 3, 1).date()
    )
    scheme3 = LoanScheme(
        name='投资房-组合贷款',
        loan_type='combination',
        repayment_method='equal_installment',
        repayment_cycle='monthly',
        total_amount=2000000,
        commercial_amount=1200000,
        commercial_rate=3.50,
        fund_rate=3.325,
        fund_amount=800000,
        loan_years=30,
        start_date=datetime(2025, 2, 1).date()
    )
    db.session.add_all([scheme1, scheme2, scheme3])
    db.session.commit()

    for scheme in [scheme1, scheme2, scheme3]:
        months = scheme.loan_years * 12
        if scheme.loan_type == 'combination':
            _, schedule = calc_combination_loan(
                scheme.commercial_amount, scheme.commercial_rate / 100,
                scheme.fund_amount, scheme.fund_rate / 100,
                months, scheme.repayment_method, scheme.repayment_cycle
            )
        elif scheme.loan_type == 'commercial':
            _, schedule = calc_equal_installment(scheme.total_amount, scheme.commercial_rate / 100, months, scheme.repayment_cycle)
        else:
            _, schedule = calc_equal_principal(scheme.total_amount, scheme.fund_rate / 100, months, scheme.repayment_cycle)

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

        for i in range(min(5, len(calendar))):
            cal_item = calendar[i]
            s_item = schedule[i] if i < len(schedule) else {}
            actual = ActualRepayment(
                scheme_id=scheme.id,
                period=cal_item['period'],
                pay_date=datetime.strptime(cal_item['due_date'], '%Y-%m-%d').date(),
                actual_amount=cal_item['total_payment'],
                actual_principal=cal_item['principal'],
                actual_interest=cal_item['interest'],
                note='按时还款'
            )
            db.session.add(actual)

        for r in RepaymentRecord.query.filter_by(scheme_id=scheme.id).filter(RepaymentRecord.due_date >= datetime.now().date()).limit(12).all():
            remind_date = r.due_date - timedelta(days=3)
            if remind_date >= datetime.now().date() - timedelta(days=30):
                reminder = RepaymentReminder(
                    scheme_id=scheme.id,
                    remind_date=remind_date,
                    due_date=r.due_date,
                    amount=r.total_payment,
                    days_before=3
                )
                db.session.add(reminder)

    db.session.commit()
    print('测试数据生成完成！')
    print(f'  LPR数据: {len(lpr_records)} 条')
    print(f'  贷款方案: 3 个')
    print(f'  还款记录: {RepaymentRecord.query.count()} 条')
    print(f'  实际还款: {ActualRepayment.query.count()} 条')
    print(f'  还款提醒: {RepaymentReminder.query.count()} 条')
