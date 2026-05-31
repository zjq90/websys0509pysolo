from flask import Blueprint, request, jsonify
from app import db
from app.models.models import LPRData
from app.utils.lpr_helper import get_latest_lpr, get_all_latest_lpr
from datetime import datetime

lpr_bp = Blueprint('lpr', __name__)


@lpr_bp.route('/latest', methods=['GET'])
def get_latest():
    result = get_all_latest_lpr()
    return jsonify(result)


@lpr_bp.route('/history', methods=['GET'])
def get_history():
    lpr_type = request.args.get('type')
    query = LPRData.query
    if lpr_type:
        query = query.filter_by(lpr_type=lpr_type)
    records = query.order_by(LPRData.effective_date.desc()).all()

    result = []
    for r in records:
        result.append({
            'id': r.id,
            'lpr_type': r.lpr_type,
            'rate': r.rate,
            'effective_date': r.effective_date.strftime('%Y-%m-%d'),
            'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S') if r.created_at else None
        })
    return jsonify(result)


@lpr_bp.route('/update', methods=['POST'])
def update_lpr():
    data = request.get_json()
    lpr_type = data.get('lpr_type')
    rate = data.get('rate')
    effective_date = data.get('effective_date', datetime.now().strftime('%Y-%m-%d'))

    if not lpr_type or rate is None:
        return jsonify({'error': '缺少必要参数'}), 400

    record = LPRData(
        lpr_type=lpr_type,
        rate=rate,
        effective_date=datetime.strptime(effective_date, '%Y-%m-%d').date()
    )
    db.session.add(record)
    db.session.commit()

    return jsonify({'id': record.id, 'message': 'LPR数据已更新'}), 201


@lpr_bp.route('/fund_rate', methods=['GET'])
def get_fund_rate():
    loan_years = request.args.get('loan_years', default=30, type=int)
    fund_type = 'fund_1_5' if loan_years <= 5 else 'fund_5_plus'
    rate = get_latest_lpr(fund_type)
    return jsonify({
        'fund_type': fund_type,
        'loan_years': loan_years,
        'rate': rate
    })


@lpr_bp.route('/match', methods=['POST'])
def match_rate():
    data = request.get_json()
    loan_type = data.get('loan_type', 'commercial')
    loan_years = data.get('loan_years', 30)
    is_first_home = data.get('is_first_home', True)

    if loan_type == 'commercial':
        lpr_type = '5y' if loan_years > 5 else '1y'
        base_rate = get_latest_lpr(lpr_type)
        if base_rate is None:
            base_rate = 3.6

        if is_first_home:
            adjusted_rate = base_rate - 0.2
        else:
            adjusted_rate = base_rate + 0.6

        return jsonify({
            'loan_type': 'commercial',
            'lpr_type': lpr_type,
            'base_lpr': base_rate,
            'adjustment': -0.2 if is_first_home else 0.6,
            'final_rate': round(adjusted_rate, 4),
            'rate_percent': f'{round(adjusted_rate, 2)}%'
        })
    else:
        fund_type = 'fund_1_5' if loan_years <= 5 else 'fund_5_plus'
        rate = get_latest_lpr(fund_type)
        if rate is None:
            rate = 3.325

        return jsonify({
            'loan_type': 'fund',
            'fund_type': fund_type,
            'rate': rate,
            'rate_percent': f'{round(rate, 3)}%'
        })
