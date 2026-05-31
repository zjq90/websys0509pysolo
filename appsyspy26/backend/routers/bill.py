from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime, timedelta
import os
from openpyxl import Workbook
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

from backend.database import get_db
from backend.models.rent import Bill, Payment, ReminderTemplate
from backend.models.contract import Contract
from backend.models.tenant import Tenant
from backend.models.property import Property
from backend.schemas.rent import (
    BillCreate, BillUpdate, BillResponse,
    PaymentCreate, PaymentResponse,
    DashboardStats, MonthlyReportItem
)
from backend.config import settings

router = APIRouter(prefix="/bills", tags=["账单管理"])


def generate_bill_number():
    now = datetime.now()
    return f"ZD{now.strftime('%Y%m%d%H%M%S')}"


@router.post("", response_model=BillResponse, summary="创建账单")
def create_bill(bill_in: BillCreate, db: Session = Depends(get_db)):
    db_contract = db.query(Contract).filter(Contract.id == bill_in.contract_id).first()
    if not db_contract:
        raise HTTPException(status_code=404, detail="合同不存在")
    
    bill_data = bill_in.model_dump()
    bill_data["bill_number"] = generate_bill_number()
    
    db_bill = Bill(**bill_data)
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    
    if db_bill.contract and db_bill.contract.tenant:
        db_bill.tenant_name = db_bill.contract.tenant.name
        db_bill.tenant_phone = db_bill.contract.tenant.phone
    if db_bill.contract and db_bill.contract.property:
        db_bill.property_address = db_bill.contract.property.address
    
    return db_bill


@router.post("/generate-batch", summary="批量生成账单（根据合同自动生成）")
def generate_bills(
    contract_ids: Optional[List[int]] = None,
    period: str = Query(..., description="账期，如2024-01"),
    db: Session = Depends(get_db)
):
    query = db.query(Contract).filter(Contract.is_active == True)
    if contract_ids:
        query = query.filter(Contract.id.in_(contract_ids))
    
    contracts = query.all()
    generated = 0
    
    year, month = map(int, period.split("-"))
    period_start = date(year, month, 1)
    if month == 12:
        period_end = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        period_end = date(year, month + 1, 1) - timedelta(days=1)
    
    for contract in contracts:
        existing = db.query(Bill).filter(
            Bill.contract_id == contract.id,
            Bill.period_start == period_start
        ).first()
        if existing:
            continue
        
        total_amount = contract.monthly_rent
        if contract.rent_settings:
            for fee in contract.rent_settings.additional_fees or {}:
                total_amount += contract.rent_settings.additional_fees[fee]
        
        bill = Bill(
            contract_id=contract.id,
            bill_number=generate_bill_number(),
            period_start=period_start,
            period_end=period_end,
            due_date=date(year, month, contract.rent_settings[0].due_day if contract.rent_settings else 1),
            base_rent=contract.monthly_rent,
            total_amount=total_amount,
            status="unpaid"
        )
        db.add(bill)
        generated += 1
    
    db.commit()
    return {"generated": generated, "total_contracts": len(contracts)}


@router.get("", response_model=List[BillResponse], summary="获取账单列表")
def get_bills(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    contract_id: Optional[int] = None,
    period: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Bill)
    if status:
        query = query.filter(Bill.status == status)
    if contract_id:
        query = query.filter(Bill.contract_id == contract_id)
    if period:
        year, month = map(int, period.split("-"))
        query = query.filter(
            Bill.period_start >= date(year, month, 1),
            Bill.period_start < date(year, month + 1, 1) if month < 12 else date(year + 1, 1, 1)
        )
    
    bills = query.order_by(Bill.due_date.desc()).offset(skip).limit(limit).all()
    today = date.today()
    
    for bill in bills:
        if bill.contract and bill.contract.tenant:
            bill.tenant_name = bill.contract.tenant.name
            bill.tenant_phone = bill.contract.tenant.phone
        if bill.contract and bill.contract.property:
            bill.property_address = bill.contract.property.address
        
        if bill.status == "unpaid" and bill.due_date < today:
            bill.days_overdue = (today - bill.due_date).days
        else:
            bill.days_overdue = 0
    
    return bills


@router.get("/{bill_id}", response_model=BillResponse, summary="获取账单详情")
def get_bill(bill_id: int, db: Session = Depends(get_db)):
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if not db_bill:
        raise HTTPException(status_code=404, detail="账单不存在")
    
    if db_bill.contract and db_bill.contract.tenant:
        db_bill.tenant_name = db_bill.contract.tenant.name
        db_bill.tenant_phone = db_bill.contract.tenant.phone
    if db_bill.contract and db_bill.contract.property:
        db_bill.property_address = db_bill.contract.property.address
    
    return db_bill


@router.put("/{bill_id}", response_model=BillResponse, summary="更新账单状态")
def update_bill(bill_id: int, bill_in: BillUpdate, db: Session = Depends(get_db)):
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if not db_bill:
        raise HTTPException(status_code=404, detail="账单不存在")
    
    update_data = bill_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_bill, key, value)
    
    if bill_in.paid_amount and bill_in.paid_amount >= db_bill.total_amount:
        db_bill.status = "paid"
    elif bill_in.paid_amount and bill_in.paid_amount > 0:
        db_bill.status = "partial"
    
    db.commit()
    db.refresh(db_bill)
    return db_bill


@router.post("/{bill_id}/pay", response_model=PaymentResponse, summary="登记收款")
def record_payment(bill_id: int, payment_in: PaymentCreate, db: Session = Depends(get_db)):
    db_bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if not db_bill:
        raise HTTPException(status_code=404, detail="账单不存在")
    
    payment_data = payment_in.model_dump()
    payment_data["bill_id"] = bill_id
    db_payment = Payment(**payment_data)
    db.add(db_payment)
    
    db_bill.paid_amount += payment_in.amount
    if db_bill.paid_amount >= db_bill.total_amount:
        db_bill.status = "paid"
    elif db_bill.paid_amount > 0:
        db_bill.status = "partial"
    db_bill.payment_method = payment_in.payment_method
    db_bill.payment_date = payment_in.payment_date
    
    db.commit()
    db.refresh(db_payment)
    return db_payment


@router.get("/{bill_id}/payments", response_model=List[PaymentResponse], summary="获取账单收款记录")
def get_bill_payments(bill_id: int, db: Session = Depends(get_db)):
    payments = db.query(Payment).filter(Payment.bill_id == bill_id).order_by(Payment.payment_date.desc()).all()
    return payments


@router.get("/dashboard/stats", response_model=DashboardStats, summary="获取首页统计数据")
def get_dashboard_stats(db: Session = Depends(get_db)):
    today = date.today()
    first_day = date(today.year, today.month, 1)
    
    total_properties = db.query(Property).count()
    total_tenants = db.query(Tenant).count()
    active_contracts = db.query(Contract).filter(Contract.is_active == True).count()
    
    pending_bills = db.query(Bill).filter(Bill.status.in_(["unpaid", "partial"])).all()
    pending_rent_count = len(pending_bills)
    total_unpaid = sum(b.total_amount - b.paid_amount for b in pending_bills)
    
    overdue_bills = [b for b in pending_bills if b.due_date < today]
    overdue_count = len(overdue_bills)
    total_overdue = sum(b.total_amount - b.paid_amount for b in overdue_bills)
    
    month_bills = db.query(Bill).filter(
        Bill.period_start >= first_day,
        Bill.period_start < date(today.year, today.month + 1, 1) if today.month < 12 else date(today.year + 1, 1, 1)
    ).all()
    month_expected = sum(b.total_amount for b in month_bills)
    month_income = sum(b.paid_amount for b in month_bills)
    
    upcoming_reminders = db.query(Bill).filter(
        Bill.status == "unpaid",
        Bill.due_date >= today,
        Bill.due_date <= today + timedelta(days=7)
    ).count()
    
    expiring_contracts = db.query(Contract).filter(
        Contract.is_active == True,
        Contract.end_date >= today,
        Contract.end_date <= today + timedelta(days=30)
    ).count()
    
    return DashboardStats(
        total_properties=total_properties,
        total_tenants=total_tenants,
        active_contracts=active_contracts,
        pending_rent_count=pending_rent_count,
        overdue_count=overdue_count,
        total_unpaid=total_unpaid,
        total_overdue=total_overdue,
        month_income=month_income,
        month_expected=month_expected,
        upcoming_reminders=upcoming_reminders,
        expiring_contracts=expiring_contracts
    )


@router.get("/reports/monthly", response_model=List[MonthlyReportItem], summary="获取月度收款报表")
def get_monthly_report(
    start_month: str = Query(..., description="开始月份，如2024-01"),
    end_month: str = Query(..., description="结束月份，如2024-12"),
    db: Session = Depends(get_db)
):
    start_year, start_m = map(int, start_month.split("-"))
    end_year, end_m = map(int, end_month.split("-"))
    
    reports = []
    current = date(start_year, start_m, 1)
    end = date(end_year, end_m, 1)
    
    while current <= end:
        next_month = date(current.year, current.month + 1, 1) if current.month < 12 else date(current.year + 1, 1, 1)
        
        bills = db.query(Bill).filter(
            Bill.period_start >= current,
            Bill.period_start < next_month
        ).all()
        
        expected = sum(b.total_amount for b in bills)
        actual = sum(b.paid_amount for b in bills)
        unpaid = expected - actual
        paid_count = sum(1 for b in bills if b.status == "paid")
        
        reports.append(MonthlyReportItem(
            month=current.strftime("%Y-%m"),
            expected_amount=expected,
            actual_amount=actual,
            unpaid_amount=unpaid,
            bill_count=len(bills),
            paid_count=paid_count
        ))
        
        current = next_month
    
    return reports


@router.get("/export/excel", summary="导出账单Excel")
def export_excel(
    period: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Bill)
    if period:
        year, month = map(int, period.split("-"))
        query = query.filter(
            Bill.period_start >= date(year, month, 1),
            Bill.period_start < date(year, month + 1, 1) if month < 12 else date(year + 1, 1, 1)
        )
    if status:
        query = query.filter(Bill.status == status)
    
    bills = query.all()
    
    wb = Workbook()
    ws = wb.active
    ws.title = "收款账单"
    
    headers = ["账单编号", "租客", "房源", "账期", "应收金额", "已收金额", "状态", "收款方式", "收款日期", "备注"]
    ws.append(headers)
    
    for bill in bills:
        tenant_name = bill.contract.tenant.name if bill.contract and bill.contract.tenant else ""
        property_addr = bill.contract.property.address if bill.contract and bill.contract.property else ""
        period = f"{bill.period_start} ~ {bill.period_end}"
        
        status_map = {"unpaid": "未收", "partial": "部分收", "paid": "已收"}
        status_text = status_map.get(bill.status, bill.status)
        
        ws.append([
            bill.bill_number,
            tenant_name,
            property_addr,
            period,
            bill.total_amount,
            bill.paid_amount,
            status_text,
            bill.payment_method or "",
            str(bill.payment_date) if bill.payment_date else "",
            bill.notes or ""
        ])
    
    filename = f"账单导出_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"
    filepath = settings.EXPORT_DIR / filename
    wb.save(filepath)
    
    return {"filename": filename, "filepath": str(filepath)}


@router.get("/export/pdf", summary="导出账单PDF")
def export_pdf(
    bill_id: int,
    db: Session = Depends(get_db)
):
    bill = db.query(Bill).filter(Bill.id == bill_id).first()
    if not bill:
        raise HTTPException(status_code=404, detail="账单不存在")
    
    tenant_name = bill.contract.tenant.name if bill.contract and bill.contract.tenant else ""
    tenant_phone = bill.contract.tenant.phone if bill.contract and bill.contract.tenant else ""
    property_addr = bill.contract.property.address if bill.contract and bill.contract.property else ""
    
    filename = f"账单_{bill.bill_number}.pdf"
    filepath = settings.EXPORT_DIR / filename
    
    doc = SimpleDocTemplate(str(filepath), pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []
    
    elements.append(Paragraph("收租账单", styles["Title"]))
    elements.append(Paragraph(f"<br/>账单编号：{bill.bill_number}", styles["Normal"]))
    elements.append(Paragraph(f"租客：{tenant_name} ({tenant_phone})", styles["Normal"]))
    elements.append(Paragraph(f"房源：{property_addr}", styles["Normal"]))
    elements.append(Paragraph(f"账期：{bill.period_start} 至 {bill.period_end}", styles["Normal"]))
    elements.append(Paragraph(f"截止日期：{bill.due_date}<br/><br/>", styles["Normal"]))
    
    data = [
        ["项目", "金额(元)"],
        ["基础房租", bill.base_rent],
        ["水费", bill.water_fee],
        ["电费", bill.electricity_fee],
        ["燃气费", bill.gas_fee],
        ["网费", bill.internet_fee],
        ["物业费", bill.property_fee],
        ["其他费用", bill.other_fees],
        ["滞纳金", bill.late_fee],
        ["合计", bill.total_amount],
    ]
    
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    elements.append(table)
    
    status_map = {"unpaid": "未收款", "partial": "部分收款", "paid": "已收款"}
    elements.append(Paragraph(f"<br/><br/>状态：{status_map.get(bill.status, bill.status)}", styles["Normal"]))
    elements.append(Paragraph(f"已收款：{bill.paid_amount} 元", styles["Normal"]))
    if bill.payment_date:
        elements.append(Paragraph(f"收款日期：{bill.payment_date}", styles["Normal"]))
    
    doc.build(elements)
    
    return {"filename": filename, "filepath": str(filepath)}
