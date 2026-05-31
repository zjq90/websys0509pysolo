from app import db
from app.models.models import LPRData
from datetime import date

LPR_INIT_DATA = [
    {'lpr_type': '1y', 'rate': 3.10, 'effective_date': date(2025, 5, 20)},
    {'lpr_type': '5y', 'rate': 3.60, 'effective_date': date(2025, 5, 20)},
    {'lpr_type': 'fund_1_5', 'rate': 2.85, 'effective_date': date(2025, 1, 1)},
    {'lpr_type': 'fund_5_plus', 'rate': 3.325, 'effective_date': date(2025, 1, 1)},
]


def init_lpr_data():
    count = LPRData.query.count()
    if count == 0:
        for item in LPR_INIT_DATA:
            record = LPRData(
                lpr_type=item['lpr_type'],
                rate=item['rate'],
                effective_date=item['effective_date']
            )
            db.session.add(record)
        db.session.commit()


def get_latest_lpr(lpr_type):
    record = LPRData.query.filter_by(lpr_type=lpr_type).order_by(LPRData.effective_date.desc()).first()
    return record.rate if record else None


def get_all_latest_lpr():
    result = {}
    types = ['1y', '5y', 'fund_1_5', 'fund_5_plus']
    for t in types:
        rate = get_latest_lpr(t)
        result[t] = rate
    return result
