from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime, timedelta
import re

from backend.database import get_db
from backend.models.rent import Reminder, ReminderTemplate, Bill
from backend.models.contract import Contract
from backend.models.tenant import Tenant
from backend.schemas.rent import (
    ReminderCreate, ReminderResponse,
    ReminderTemplateCreate, ReminderTemplateUpdate, ReminderTemplateResponse,
    ReminderSendRequest, ReminderBatchRequest
)

router = APIRouter(prefix="/reminders", tags=["智能提醒与催缴"])


def render_template(template: str, context: dict) -> str:
    def replacer(match):
        key = match.group(1)
        return str(context.get(key, ''))
    return re.sub(r'\{(\w+)\}', replacer, template)


@router.get("/templates", response_model=List[ReminderTemplateResponse], summary="获取催缴模板列表")
def get_templates(template_type: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(ReminderTemplate).filter(ReminderTemplate.is_active == True)
    if template_type:
        query = query.filter(ReminderTemplate.template_type == template_type)
    return query.all()


@router.post("/templates/init", summary="初始化内置催缴模板（温和/正式/幽默）")
def init_builtin_templates(db: Session = Depends(get_db)):
    builtin_templates = [
        {
            "template_name": "温和提醒",
            "template_type": "rent_reminder",
            "content": "亲爱的{tenant_name}您好，温馨提醒：{property_address}的{bill_period}房租{amount}元将于{due_date}到期，请您按时缴纳，感谢配合！",
            "is_builtin": True
        },
        {
            "template_name": "正式通知",
            "template_type": "rent_reminder",
            "content": "{tenant_name}先生/女士：您承租的{property_address}房屋，{bill_period}租金{amount}元已到期，请于{due_date}前缴纳，逾期将按合同约定收取滞纳金。",
            "is_builtin": True
        },
        {
            "template_name": "幽默催缴",
            "template_type": "rent_reminder",
            "content": "嘿{tenant_name}，又到了快乐的交租日啦！{property_address}的{bill_period}房租{amount}元准备好了吗？你的房东正在眼巴巴等着呢~ 记得{due_date}前交哦！",
            "is_builtin": True
        },
        {
            "template_name": "欠租催缴",
            "template_type": "overdue_reminder",
            "content": "{tenant_name}您好，您承租的{property_address}{bill_period}房租已逾期{overdue_days}天，欠款金额{amount}元，请尽快缴纳，避免影响您的信用记录。",
            "is_builtin": True
        },
        {
            "template_name": "合同到期提醒",
            "template_type": "contract_expiry",
            "content": "{tenant_name}您好，您承租的{property_address}房屋租赁合同将于{expiry_date}到期，请提前{days_left}天与我联系确认是否续约。",
            "is_builtin": True
        }
    ]
    
    created = 0
    for tpl in builtin_templates:
        existing = db.query(ReminderTemplate).filter(
            ReminderTemplate.template_name == tpl["template_name"],
            ReminderTemplate.is_builtin == True
        ).first()
        if not existing:
            db_template = ReminderTemplate(**tpl)
            db.add(db_template)
            created += 1
    
    db.commit()
    return {"created": created}


@router.post("/templates", response_model=ReminderTemplateResponse, summary="创建自定义催缴模板")
def create_template(template_in: ReminderTemplateCreate, db: Session = Depends(get_db)):
    db_template = ReminderTemplate(**template_in.model_dump())
    db.add(db_template)
    db.commit()
    db.refresh(db_template)
    return db_template


@router.put("/templates/{template_id}", response_model=ReminderTemplateResponse, summary="更新催缴模板")
def update_template(template_id: int, template_in: ReminderTemplateUpdate, db: Session = Depends(get_db)):
    db_template = db.query(ReminderTemplate).filter(ReminderTemplate.id == template_id).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="模板不存在")
    update_data = template_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_template, key, value)
    db.commit()
    db.refresh(db_template)
    return db_template


@router.delete("/templates/{template_id}", summary="删除催缴模板")
def delete_template(template_id: int, db: Session = Depends(get_db)):
    db_template = db.query(ReminderTemplate).filter(ReminderTemplate.id == template_id).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="模板不存在")
    if db_template.is_builtin:
        raise HTTPException(status_code=400, detail="内置模板不可删除")
    db.delete(db_template)
    db.commit()
    return {"message": "删除成功"}


@router.post("", response_model=ReminderResponse, summary="创建提醒")
def create_reminder(reminder_in: ReminderCreate, db: Session = Depends(get_db)):
    db_reminder = Reminder(**reminder_in.model_dump())
    db.add(db_reminder)
    db.commit()
    db.refresh(db_reminder)
    return db_reminder


@router.get("", response_model=List[ReminderResponse], summary="获取提醒列表")
def get_reminders(
    skip: int = 0,
    limit: int = 100,
    is_sent: Optional[bool] = None,
    reminder_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Reminder).filter(Reminder.is_active == True)
    if is_sent is not None:
        query = query.filter(Reminder.is_sent == is_sent)
    if reminder_type:
        query = query.filter(Reminder.reminder_type == reminder_type)
    return query.order_by(Reminder.reminder_date.desc()).offset(skip).limit(limit).all()


@router.post("/generate-auto", summary="自动生成收租和到期提醒")
def generate_auto_reminders(db: Session = Depends(get_db)):
    today = date.today()
    generated = 0
    
    active_contracts = db.query(Contract).filter(Contract.is_active == True).all()
    
    for contract in active_contracts:
        rent_setting = contract.rent_settings[0] if contract.rent_settings else None
        reminder_days = rent_setting.reminder_days if rent_setting else 3
        
        unpaid_bills = db.query(Bill).filter(
            Bill.contract_id == contract.id,
            Bill.status.in_(["unpaid", "partial"]),
            Bill.due_date >= today,
            Bill.due_date <= today + timedelta(days=reminder_days),
            Bill.reminder_sent == False
        ).all()
        
        for bill in unpaid_bills:
            existing = db.query(Reminder).filter(
                Reminder.bill_id == bill.id,
                Reminder.reminder_type == "rent_reminder",
                Reminder.is_sent == False
            ).first()
            if not existing:
                tenant_name = contract.tenant.name if contract.tenant else ""
                property_addr = contract.property.address if contract.property else ""
                
                reminder = Reminder(
                    reminder_type="rent_reminder",
                    contract_id=contract.id,
                    bill_id=bill.id,
                    title=f"收租提醒 - {tenant_name}",
                    content=f"温馨提醒：{tenant_name}您好，{property_addr}的房租将于{bill.due_date}到期，请及时缴纳。",
                    reminder_date=bill.due_date - timedelta(days=reminder_days),
                    send_channel="app"
                )
                db.add(reminder)
                generated += 1
        
        days_left = (contract.end_date - today).days
        if 0 < days_left <= 30:
            existing = db.query(Reminder).filter(
                Reminder.contract_id == contract.id,
                Reminder.reminder_type == "contract_expiry",
                Reminder.is_sent == False
            ).first()
            if not existing:
                tenant_name = contract.tenant.name if contract.tenant else ""
                property_addr = contract.property.address if contract.property else ""
                
                reminder = Reminder(
                    reminder_type="contract_expiry",
                    contract_id=contract.id,
                    title=f"合同到期提醒 - {tenant_name}",
                    content=f"提醒：{tenant_name}的{property_addr}房屋租赁合同还有{days_left}天到期，请及时确认续约。",
                    reminder_date=today,
                    send_channel="app"
                )
                db.add(reminder)
                generated += 1
        
        overdue_bills = db.query(Bill).filter(
            Bill.contract_id == contract.id,
            Bill.status.in_(["unpaid", "partial"]),
            Bill.due_date < today
        ).all()
        
        for bill in overdue_bills:
            if bill.reminder_count < 7:
                last_sent = bill.last_reminder_date
                if not last_sent or (today - last_sent.date()).days >= 1:
                    tenant_name = contract.tenant.name if contract.tenant else ""
                    property_addr = contract.property.address if contract.property else ""
                    overdue_days = (today - bill.due_date).days
                    
                    reminder = Reminder(
                        reminder_type="overdue_reminder",
                        contract_id=contract.id,
                        bill_id=bill.id,
                        title=f"欠租催缴 - {tenant_name}",
                        content=f"催缴通知：{tenant_name}您好，{property_addr}的房租已逾期{overdue_days}天，请尽快缴纳。",
                        reminder_date=today,
                        send_channel="app"
                    )
                    db.add(reminder)
                    
                    bill.reminder_count += 1
                    bill.last_reminder_date = datetime.now()
                    generated += 1
    
    db.commit()
    return {"generated": generated}


@router.post("/send", summary="发送催缴通知（支持短信/微信等多渠道）")
def send_reminders(
    request: ReminderSendRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    results = []
    
    for reminder_id in request.reminder_ids:
        reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            continue
        
        bill = db.query(Bill).filter(Bill.id == reminder.bill_id).first() if reminder.bill_id else None
        contract = db.query(Contract).filter(Contract.id == reminder.contract_id).first() if reminder.contract_id else None
        tenant = db.query(Tenant).filter(Tenant.id == contract.tenant_id).first() if contract else None
        
        phone = tenant.phone if tenant else ""
        message = reminder.content
        
        if request.channel == "sms":
            print(f"[模拟发送短信] 至 {phone}: {message}")
        elif request.channel == "wechat":
            print(f"[模拟发送微信] 至 {tenant.name if tenant else ''}: {message}")
        
        reminder.is_sent = True
        reminder.sent_at = datetime.now()
        reminder.send_channel = request.channel
        
        if bill:
            bill.reminder_sent = True
            bill.last_reminder_date = datetime.now()
            bill.reminder_count += 1
        
        results.append({
            "reminder_id": reminder_id,
            "phone": phone,
            "channel": request.channel,
            "message": message,
            "status": "sent"
        })
    
    db.commit()
    return {"sent": len(results), "results": results}


@router.post("/batch-send", summary="批量发送催缴通知")
def batch_send_reminders(
    request: ReminderBatchRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    template = db.query(ReminderTemplate).filter(ReminderTemplate.id == request.template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    
    today = date.today()
    results = []
    
    for bill_id in request.bill_ids:
        bill = db.query(Bill).filter(Bill.id == bill_id).first()
        if not bill:
            continue
        
        contract = bill.contract
        tenant = contract.tenant if contract else None
        property_addr = contract.property.address if contract and contract.property else ""
        
        overdue_days = (today - bill.due_date).days if bill.due_date < today else 0
        
        context = {
            "tenant_name": tenant.name if tenant else "",
            "property_address": property_addr,
            "bill_period": f"{bill.period_start}~{bill.period_end}",
            "amount": f"{bill.total_amount - bill.paid_amount:.2f}",
            "due_date": str(bill.due_date),
            "overdue_days": overdue_days,
            "expiry_date": str(contract.end_date) if contract else "",
            "days_left": (contract.end_date - today).days if contract else 0
        }
        
        message = render_template(template.content, context)
        
        reminder = Reminder(
            reminder_type=template.template_type,
            contract_id=bill.contract_id,
            bill_id=bill.id,
            title=f"{template.template_name} - {tenant.name if tenant else ''}",
            content=message,
            reminder_date=today,
            is_sent=True,
            sent_at=datetime.now(),
            send_channel=request.channel
        )
        db.add(reminder)
        
        bill.reminder_sent = True
        bill.last_reminder_date = datetime.now()
        bill.reminder_count += 1
        
        phone = tenant.phone if tenant else ""
        if request.channel == "sms":
            print(f"[模拟发送短信] 至 {phone}: {message}")
        elif request.channel == "wechat":
            print(f"[模拟发送微信] 至 {tenant.name if tenant else ''}: {message}")
        
        results.append({
            "bill_id": bill_id,
            "phone": phone,
            "tenant_name": tenant.name if tenant else "",
            "message": message,
            "status": "sent"
        })
    
    db.commit()
    return {"sent": len(results), "results": results}


@router.post("/send-sms/{phone}", summary="模拟调用手机原生短信功能")
def send_sms(phone: str, message: str):
    print(f"[调用原生短信] 号码: {phone}, 内容: {message}")
    return {
        "status": "success",
        "phone": phone,
        "message": message,
        "note": "真实部署时需集成运营商短信网关或调用移动端原生API"
    }
