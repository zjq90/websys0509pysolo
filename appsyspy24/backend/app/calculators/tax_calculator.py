def calc_deed_tax(house_price, house_area, is_first_home, city_type='1'):
    if is_first_home:
        if house_area <= 90:
            rate = 0.01
        else:
            rate = 0.015
    else:
        if house_area <= 90:
            rate = 0.01
        else:
            rate = 0.02

    tax = house_price * rate
    return round(tax, 2), rate


def calc_maintenance_fund(house_price, house_area, city_type='1'):
    rate_mapping = {
        '1': (2000, 0.02),
        '2': (1500, 0.02),
        '3': (1200, 0.02),
    }
    unit_price, rate = rate_mapping.get(city_type, (1500, 0.02))

    fund_by_area = house_area * rate * unit_price
    fund_by_price = house_price * rate
    fund = min(fund_by_area, fund_by_price)

    return round(fund, 2), rate


def calc_other_tax(house_price, is_first_home, city_type='1'):
    stamp_tax = 5
    notary_fee = round(house_price * 0.003, 2)
    registration_fee = 80
    total = stamp_tax + notary_fee + registration_fee
    return round(total, 2), {
        'stamp_tax': stamp_tax,
        'notary_fee': notary_fee,
        'registration_fee': registration_fee
    }


def estimate_total_tax(house_price, house_area, is_first_home, city_type='1'):
    deed_tax, deed_rate = calc_deed_tax(house_price, house_area, is_first_home, city_type)
    maintenance_fund, maintenance_rate = calc_maintenance_fund(house_price, house_area, city_type)
    other_tax, other_detail = calc_other_tax(house_price, is_first_home, city_type)

    total = deed_tax + maintenance_fund + other_tax

    return {
        'house_price': house_price,
        'house_area': house_area,
        'is_first_home': is_first_home,
        'city_type': city_type,
        'deed_tax': deed_tax,
        'deed_tax_rate': deed_rate,
        'maintenance_fund': maintenance_fund,
        'maintenance_fund_rate': maintenance_rate,
        'other_tax': other_tax,
        'other_tax_detail': other_detail,
        'total_tax': round(total, 2)
    }
