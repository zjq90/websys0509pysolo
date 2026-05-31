from flask import Blueprint, request, jsonify
from app import db
from app.models.models import TaxEstimation
from app.calculators.tax_calculator import estimate_total_tax
from datetime import datetime

tax_bp = Blueprint('tax', __name__)


@tax_bp.route('/estimate', methods=['POST'])
def estimate_tax():
    data = request.get_json()
    house_price = data.get('house_price', 0)
    house_area = data.get('house_area', 0)
    is_first_home = data.get('is_first_home', True)
    city_type = data.get('city_type', '1')

    result = estimate_total_tax(house_price, house_area, is_first_home, city_type)

    estimation = TaxEstimation(
        house_price=house_price,
        house_area=house_area,
        is_first_home=is_first_home,
        city_type=city_type,
        deed_tax=result['deed_tax'],
        deed_tax_rate=result['deed_tax_rate'],
        maintenance_fund=result['maintenance_fund'],
        maintenance_fund_rate=result['maintenance_fund_rate'],
        other_tax=result['other_tax'],
        total_tax=result['total_tax']
    )
    db.session.add(estimation)
    db.session.commit()

    result['id'] = estimation.id
    return jsonify(result)


@tax_bp.route('/history', methods=['GET'])
def tax_history():
    records = TaxEstimation.query.order_by(TaxEstimation.created_at.desc()).limit(20).all()
    result = []
    for r in records:
        result.append({
            'id': r.id,
            'house_price': r.house_price,
            'house_area': r.house_area,
            'is_first_home': r.is_first_home,
            'deed_tax': r.deed_tax,
            'maintenance_fund': r.maintenance_fund,
            'other_tax': r.other_tax,
            'total_tax': r.total_tax,
            'created_at': r.created_at.strftime('%Y-%m-%d %H:%M:%S') if r.created_at else None
        })
    return jsonify(result)
