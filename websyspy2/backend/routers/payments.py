from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import pandas as pd
import io
from database.database import get_db
from database.models import Payment, Student, User
from schemas.schemas import PaymentCreate, PaymentResponse, BatchImportResponse
from utils.auth import get_current_active_user, require_role

router = APIRouter(prefix="/api/payments", tags=["缴费管理"])

@router.get("/", response_model=List[PaymentResponse])
def get_payments(
    student_id: int = None,
    academic_year: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(Payment)
    if student_id:
        query = query.filter(Payment.student_id == student_id)
    if academic_year:
        query = query.filter(Payment.academic_year == academic_year)
    return query.all()

@router.post("/", response_model=PaymentResponse)
def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    student = db.query(Student).filter(Student.id == payment.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db_payment = Payment(**payment.dict())
    db_payment.status = "已支付"
    db.add(db_payment)
    
    student.is_paid = True
    if student.arrears_amount > 0:
        student.arrears_amount = max(0, student.arrears_amount - payment.amount)
    
    db.commit()
    db.refresh(db_payment)
    return db_payment

@router.post("/import", response_model=BatchImportResponse)
async def import_payments(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    content = await file.read()
    success = 0
    failed = 0
    errors = []
    
    try:
        if file.filename.endswith('.xlsx'):
            df = pd.read_excel(io.BytesIO(content))
        elif file.filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(content))
        else:
            raise HTTPException(status_code=400, detail="仅支持Excel或CSV文件")
        
        for index, row in df.iterrows():
            try:
                student_id = str(row.get('学号', row.get('student_id', '')))
                amount = float(row.get('金额', row.get('amount', 0)))
                payment_type = str(row.get('缴费类型', row.get('payment_type', '学费')))
                academic_year = str(row.get('学年', row.get('academic_year', '')))
                
                student = db.query(Student).filter(Student.student_id == student_id).first()
                if not student:
                    failed += 1
                    errors.append(f"行{index+2}: 学号{student_id}不存在")
                    continue
                
                payment_no = f"PAY{datetime.now().strftime('%Y%m%d')}{success+1:04d}"
                db_payment = Payment(
                    student_id=student.id,
                    payment_no=payment_no,
                    amount=amount,
                    payment_type=payment_type,
                    academic_year=academic_year,
                    payment_date=datetime.now().date(),
                    status="已支付",
                    source="批量导入"
                )
                db.add(db_payment)
                
                student.is_paid = True
                if student.arrears_amount > 0:
                    student.arrears_amount = max(0, student.arrears_amount - amount)
                
                success += 1
            except Exception as e:
                failed += 1
                errors.append(f"行{index+2}: {str(e)}")
        
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"文件处理失败: {str(e)}")
    
    return {
        "success": success,
        "failed": failed,
        "errors": errors
    }

@router.get("/arrears")
def get_arrears_students(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    students = db.query(Student).filter(Student.arrears_amount > 0).all()
    return {
        "total": len(students),
        "total_arrears": sum(s.arrears_amount for s in students),
        "students": [
            {
                "student_id": s.student_id,
                "name": s.name,
                "college": s.college,
                "major": s.major,
                "arrears_amount": s.arrears_amount
            }
            for s in students
        ]
    }
