import sys
sys.path.insert(0, ".")

from datetime import date, datetime, timedelta
from backend.database import SessionLocal, Base, engine
from backend.models.property import Property, PropertyImage
from backend.models.tenant import Tenant
from backend.models.contract import Contract
from backend.models.rent import Bill, Payment, RentSetting, ReminderTemplate, Reminder
from backend.models.utility import UtilityPrice, UtilityReading, UtilityBill
from backend.models.maintenance import Maintenance, Memo, Communication


def init_test_data():
    print("创建数据库表...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        print("开始初始化测试数据...")
        
        print("1. 初始化催缴模板...")
        builtin_templates = [
            {"template_name": "温和提醒", "template_type": "rent_reminder",
             "content": "亲爱的{tenant_name}您好，温馨提醒：{property_address}的{bill_period}房租{amount}元将于{due_date}到期，请您按时缴纳，感谢配合！", "is_builtin": True},
            {"template_name": "正式通知", "template_type": "rent_reminder",
             "content": "{tenant_name}先生/女士：您承租的{property_address}房屋，{bill_period}租金{amount}元已到期，请于{due_date}前缴纳，逾期将按合同约定收取滞纳金。", "is_builtin": True},
            {"template_name": "幽默催缴", "template_type": "rent_reminder",
             "content": "嘿{tenant_name}，又到了快乐的交租日啦！{property_address}的{bill_period}房租{amount}元准备好了吗？你的房东正在眼巴巴等着呢~ 记得{due_date}前交哦！", "is_builtin": True},
            {"template_name": "欠租催缴", "template_type": "overdue_reminder",
             "content": "{tenant_name}您好，您承租的{property_address}{bill_period}房租已逾期{overdue_days}天，欠款金额{amount}元，请尽快缴纳，避免影响您的信用记录。", "is_builtin": True},
            {"template_name": "合同到期提醒", "template_type": "contract_expiry",
             "content": "{tenant_name}您好，您承租的{property_address}房屋租赁合同将于{expiry_date}到期，请提前{days_left}天与我联系确认是否续约。", "is_builtin": True}
        ]
        for tpl in builtin_templates:
            existing = db.query(ReminderTemplate).filter(
                ReminderTemplate.template_name == tpl["template_name"],
                ReminderTemplate.is_builtin == True
            ).first()
            if not existing:
                db.add(ReminderTemplate(**tpl))
        db.commit()
        
        print("2. 初始化水电燃气价格...")
        utility_prices = [
            {"utility_type": "water", "price_name": "居民用水", "base_price": 5.0,
             "tiered_pricing": [{"min_usage": 0, "max_usage": 15, "price_per_unit": 5.0},
                               {"min_usage": 15, "max_usage": 30, "price_per_unit": 7.0},
                               {"min_usage": 30, "price_per_unit": 9.0}]},
            {"utility_type": "electricity", "price_name": "居民用电", "base_price": 0.56,
             "tiered_pricing": [{"min_usage": 0, "max_usage": 240, "price_per_unit": 0.56},
                               {"min_usage": 240, "max_usage": 400, "price_per_unit": 0.61},
                               {"min_usage": 400, "price_per_unit": 0.86}]},
            {"utility_type": "gas", "price_name": "居民燃气", "base_price": 2.63,
             "tiered_pricing": [{"min_usage": 0, "max_usage": 31, "price_per_unit": 2.63},
                               {"min_usage": 31, "max_usage": 50, "price_per_unit": 2.85},
                               {"min_usage": 50, "price_per_unit": 4.25}]}
        ]
        for up in utility_prices:
            existing = db.query(UtilityPrice).filter(
                UtilityPrice.utility_type == up["utility_type"],
                UtilityPrice.is_active == True
            ).first()
            if not existing:
                db.add(UtilityPrice(**up))
        db.commit()
        
        print("3. 初始化房源数据...")
        properties_data = [
            {"address": "朝阳区建国路88号SOHO现代城A座1001", "house_type": "1居室", "area": 55.0,
             "rent_amount": 4500, "deposit": 9000, "payment_cycle": "monthly",
             "district": "朝阳区", "building": "SOHO现代城", "room_number": "A座1001",
             "appliances": "空调、冰箱、洗衣机、热水器", "notes": "朝南，采光好", "status": "rented"},
            {"address": "朝阳区建国路88号SOHO现代城B座1503", "house_type": "2居室", "area": 85.0,
             "rent_amount": 6500, "deposit": 13000, "payment_cycle": "monthly",
             "district": "朝阳区", "building": "SOHO现代城", "room_number": "B座1503",
             "appliances": "精装修，家具家电齐全", "notes": "南北通透", "status": "rented"},
            {"address": "海淀区中关村南大街5号院3号楼201", "house_type": "2居室", "area": 78.0,
             "rent_amount": 5800, "deposit": 11600, "payment_cycle": "quarterly",
             "district": "海淀区", "building": "中关村南大街5号院", "room_number": "3号楼201",
             "appliances": "空调、冰箱、洗衣机", "notes": "学区房，近地铁", "status": "rented"},
            {"address": "海淀区中关村南大街5号院3号楼502", "house_type": "1居室", "area": 45.0,
             "rent_amount": 3800, "deposit": 7600, "payment_cycle": "monthly",
             "district": "海淀区", "building": "中关村南大街5号院", "room_number": "3号楼502",
             "appliances": "基本家电", "notes": "高层，视野好", "status": "vacant"},
            {"address": "西城区金融街15号3号楼805", "house_type": "3居室", "area": 120.0,
             "rent_amount": 12000, "deposit": 24000, "payment_cycle": "yearly",
             "district": "西城区", "building": "金融街15号", "room_number": "3号楼805",
             "appliances": "豪华装修，全屋智能家居", "notes": "高端小区，物业管理好", "status": "rented"},
        ]
        properties = []
        for p_data in properties_data:
            existing = db.query(Property).filter(Property.address == p_data["address"]).first()
            if not existing:
                p = Property(**p_data)
                db.add(p)
                properties.append(p)
            else:
                properties.append(existing)
        db.commit()
        properties = db.query(Property).all()
        
        print("4. 初始化租客数据...")
        tenants_data = [
            {"name": "张三", "phone": "13800138001", "id_card": "110101199001011234",
             "email": "zhangsan@example.com", "emergency_contact": "张父", "emergency_phone": "13900139001",
             "work_unit": "北京科技有限公司", "notes": "程序员，作息规律"},
            {"name": "李四", "phone": "13800138002", "id_card": "110102199202022345",
             "email": "lisi@example.com", "emergency_contact": "李母", "emergency_phone": "13900139002",
             "work_unit": "某互联网公司", "notes": "产品经理，爱干净"},
            {"name": "王五", "phone": "13800138003", "id_card": "110103198803033456",
             "email": "wangwu@example.com", "emergency_contact": "王妻", "emergency_phone": "13900139003",
             "work_unit": "某国企", "notes": "一家三口租住"},
            {"name": "赵六", "phone": "13800138004", "id_card": "110104199504044567",
             "email": "zhaoliu@example.com", "emergency_contact": "赵兄", "emergency_phone": "13900139004",
             "work_unit": "某金融机构", "notes": "单身，经常出差"},
            {"name": "钱七", "phone": "13800138005", "id_card": "110105198505055678",
             "email": "qianqi@example.com", "emergency_contact": "钱姐", "emergency_phone": "13900139005",
             "work_unit": "某律师事务所", "notes": "高收入，稳定"},
        ]
        tenants = []
        for t_data in tenants_data:
            existing = db.query(Tenant).filter(Tenant.phone == t_data["phone"]).first()
            if not existing:
                t = Tenant(**t_data)
                db.add(t)
                tenants.append(t)
            else:
                tenants.append(existing)
        db.commit()
        tenants = db.query(Tenant).all()
        
        print("5. 初始化合同数据...")
        today = date.today()
        contracts_data = [
            {"property_id": properties[0].id, "tenant_id": tenants[0].id,
             "start_date": date(today.year, 1, 1), "end_date": date(today.year + 1, 1, 1),
             "monthly_rent": 4500, "deposit_amount": 9000, "payment_cycle": "monthly",
             "rent_increase_rate": 5},
            {"property_id": properties[1].id, "tenant_id": tenants[1].id,
             "start_date": date(today.year - 1, 6, 1), "end_date": date(today.year, 6, 1),
             "monthly_rent": 6500, "deposit_amount": 13000, "payment_cycle": "monthly",
             "rent_increase_rate": 5},
            {"property_id": properties[2].id, "tenant_id": tenants[2].id,
             "start_date": date(today.year, 3, 1), "end_date": date(today.year + 2, 3, 1),
             "monthly_rent": 5800, "deposit_amount": 11600, "payment_cycle": "quarterly",
             "rent_increase_rate": 3},
            {"property_id": properties[4].id, "tenant_id": tenants[4].id,
             "start_date": date(today.year, 1, 1), "end_date": date(today.year + 1, 12, 31),
             "monthly_rent": 12000, "deposit_amount": 24000, "payment_cycle": "yearly",
             "rent_increase_rate": 8},
        ]
        contracts = []
        for i, c_data in enumerate(contracts_data):
            c_data["contract_number"] = f"HT{today.strftime('%Y%m%d')}{i+1:03d}"
            existing = db.query(Contract).filter(
                Contract.property_id == c_data["property_id"],
                Contract.tenant_id == c_data["tenant_id"]
            ).first()
            if not existing:
                c = Contract(**c_data)
                db.add(c)
                contracts.append(c)
            else:
                contracts.append(existing)
        db.commit()
        contracts = db.query(Contract).filter(Contract.is_active == True).all()
        
        print("6. 初始化收租设置...")
        for contract in contracts:
            existing = db.query(RentSetting).filter(RentSetting.contract_id == contract.id).first()
            if not existing:
                rs = RentSetting(
                    contract_id=contract.id,
                    payment_cycle=contract.payment_cycle,
                    due_day=1,
                    reminder_days=3,
                    rent_increase_rate=contract.rent_increase_rate,
                    additional_fees={"property_fee": 200, "internet_fee": 100}
                )
                db.add(rs)
        db.commit()
        
        print("7. 初始化账单数据...")
        bills_data = []
        for contract in contracts:
            for m in range(1, 4):
                period_start = date(today.year, m, 1)
                if m == 12:
                    period_end = date(today.year + 1, 1, 1) - timedelta(days=1)
                else:
                    period_end = date(today.year, m + 1, 1) - timedelta(days=1)
                due_date = date(today.year, m, 1)
                
                additional = 300
                if contract.payment_cycle == "quarterly" and m % 3 == 0:
                    total = contract.monthly_rent * 3 + additional * 3
                elif contract.payment_cycle == "yearly" and m == 1:
                    total = contract.monthly_rent * 12 + additional * 12
                else:
                    total = contract.monthly_rent + additional
                
                status = "paid" if m < today.month else ("unpaid" if m == today.month else "unpaid")
                if m == today.month - 1 and contract.id == contracts[1].id:
                    status = "unpaid"
                
                bills_data.append({
                    "contract_id": contract.id,
                    "bill_number": f"ZD{today.strftime('%Y')}{m:02d}{contract.id:03d}",
                    "period_start": period_start,
                    "period_end": period_end,
                    "due_date": due_date,
                    "base_rent": contract.monthly_rent if contract.payment_cycle == "monthly" else contract.monthly_rent * (3 if contract.payment_cycle == "quarterly" else 12),
                    "property_fee": 200,
                    "internet_fee": 100,
                    "total_amount": total,
                    "paid_amount": total if status == "paid" else 0,
                    "status": status,
                    "payment_date": date(today.year, m, 2) if status == "paid" else None,
                    "payment_method": "wechat" if status == "paid" else None
                })
        for b_data in bills_data:
            existing = db.query(Bill).filter(Bill.bill_number == b_data["bill_number"]).first()
            if not existing:
                b = Bill(**b_data)
                db.add(b)
        db.commit()
        
        print("8. 初始化收款记录...")
        paid_bills = db.query(Bill).filter(Bill.status == "paid").all()
        for bill in paid_bills:
            existing = db.query(Payment).filter(Payment.bill_id == bill.id).first()
            if not existing and bill.payment_date:
                p = Payment(
                    bill_id=bill.id,
                    amount=bill.total_amount,
                    payment_method=bill.payment_method or "wechat",
                    payment_date=bill.payment_date,
                    transaction_id=f"TXN{bill.id:08d}"
                )
                db.add(p)
        db.commit()
        
        print("9. 初始化水电燃气读数...")
        for i, prop in enumerate(properties[:3]):
            for month in range(1, 4):
                for r_type in ["water", "electricity", "gas"]:
                    base_prev = {"water": 100, "electricity": 500, "gas": 50}
                    base_curr = {"water": 108, "electricity": 580, "gas": 55}
                    price = {"water": 5.0, "electricity": 0.56, "gas": 2.63}
                    
                    existing = db.query(UtilityReading).filter(
                        UtilityReading.property_id == prop.id,
                        UtilityReading.reading_type == r_type,
                        UtilityReading.reading_date == date(today.year, month, 25)
                    ).first()
                    if not existing:
                        ur = UtilityReading(
                            property_id=prop.id,
                            contract_id=contracts[i].id if i < len(contracts) else None,
                            reading_type=r_type,
                            previous_reading=base_prev[r_type] + (month - 1) * 10,
                            current_reading=base_curr[r_type] + (month - 1) * 10,
                            usage=base_curr[r_type] - base_prev[r_type],
                            reading_date=date(today.year, month, 25),
                            price_per_unit=price[r_type],
                            total_cost=(base_curr[r_type] - base_prev[r_type]) * price[r_type]
                        )
                        db.add(ur)
        db.commit()
        
        print("10. 初始化维修记录...")
        maintenances_data = [
            {"property_id": properties[0].id, "contract_id": contracts[0].id, "tenant_id": tenants[0].id,
             "title": "空调不制冷", "description": "租客反映空调不制冷，需要维修",
             "category": "appliance", "priority": "high", "status": "completed",
             "cost": 300, "cost_bearer": "landlord",
             "report_date": date(today.year, 2, 10), "completed_date": date(today.year, 2, 12),
             "handler": "李师傅", "handler_phone": "13700137001",
             "resolution": "加氟利昂，清洗滤网"},
            {"property_id": properties[1].id, "contract_id": contracts[1].id, "tenant_id": tenants[1].id,
             "title": "水龙头漏水", "description": "卫生间水龙头漏水",
             "category": "plumbing", "priority": "normal", "status": "pending",
             "cost": 0, "cost_bearer": "landlord",
             "report_date": date(today.year, today.month, today.day - 2)},
        ]
        for m_data in maintenances_data:
            existing = db.query(Maintenance).filter(
                Maintenance.property_id == m_data["property_id"],
                Maintenance.title == m_data["title"]
            ).first()
            if not existing:
                m = Maintenance(**m_data)
                db.add(m)
        db.commit()
        
        print("11. 初始化备忘记录...")
        memos_data = [
            {"title": "下月10号交物业费", "content": "所有房源的物业费需要在每月10号前缴纳",
             "memo_type": "reminder", "reminder_date": date(today.year, today.month, 10),
             "is_reminder": 1},
            {"title": "检查SOHO现代城消防器材", "content": "每季度检查一次消防器材",
             "memo_type": "note", "is_reminder": 0},
        ]
        for memo_data in memos_data:
            existing = db.query(Memo).filter(Memo.title == memo_data["title"]).first()
            if not existing:
                m = Memo(**memo_data)
                db.add(m)
        db.commit()
        
        print("测试数据初始化完成！")
        print(f"  - 房源: {len(properties)} 套")
        print(f"  - 租客: {len(tenants)} 人")
        print(f"  - 合同: {len(contracts)} 份")
        print(f"  - 账单: {db.query(Bill).count()} 条")
        
    except Exception as e:
        print(f"初始化失败: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_test_data()
