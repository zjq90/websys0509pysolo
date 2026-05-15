from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from database.database import get_db
from database.models import Student, User, Enrollment, Registration, StudentStatusChange
from schemas.schemas import (
    StudentCreate, StudentUpdate, StudentResponse, StudentQuery,
    EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse,
    RegistrationCreate, RegistrationUpdate, RegistrationResponse,
    StudentStatusChangeCreate, StudentStatusChangeUpdate, StudentStatusChangeResponse,
    PaginatedResponse, InfoChangeRequestCreate, InfoChangeRequestUpdate, InfoChangeRequestResponse
)
from utils.auth import get_current_active_user, require_role

router = APIRouter(prefix="/api/students", tags=["学生管理"])

@router.get("/", response_model=PaginatedResponse)
def get_students(
    name: Optional[str] = None,
    student_id: Optional[str] = None,
    college: Optional[str] = None,
    major: Optional[str] = None,
    student_type: Optional[str] = None,
    status: Optional[str] = None,
    grade: Optional[str] = None,
    is_paid: Optional[bool] = None,
    is_registered: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(Student)
    
    if name:
        query = query.filter(Student.name.contains(name))
    if student_id:
        query = query.filter(Student.student_id.contains(student_id))
    if college:
        query = query.filter(Student.college == college)
    if major:
        query = query.filter(Student.major == major)
    if student_type:
        query = query.filter(Student.student_type == student_type)
    if status:
        query = query.filter(Student.status == status)
    if grade:
        query = query.filter(Student.grade == grade)
    if is_paid is not None:
        query = query.filter(Student.is_paid == is_paid)
    if is_registered is not None:
        query = query.filter(Student.is_registered == is_registered)
    
    total = query.count()
    students = query.offset((page - 1) * page_size).limit(page_size).all()
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "data": students
    }

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    return student

@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    existing = db.query(Student).filter(Student.student_id == student.student_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="学号已存在")
    
    db_student = Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: str, student_update: StudentUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    for key, value in student_update.dict(exclude_unset=True).items():
        setattr(student, key, value)
    
    student.updated_at = datetime.now()
    db.commit()
    db.refresh(student)
    return student

@router.delete("/{student_id}")
def delete_student(student_id: str, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db.delete(student)
    db.commit()
    return {"message": "删除成功"}

@router.get("/my/info", response_model=StudentResponse)
def get_my_info(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="只有学生可以访问此接口")
    
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return student

@router.post("/enrollment/verify/{student_id}")
def verify_enrollment(
    student_id: str,
    enrollment_update: EnrollmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    enrollment = db.query(Enrollment).join(Student).filter(Student.student_id == student_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="入学记录不存在")
    
    if enrollment_update.face_verified is not None:
        enrollment.face_verified = enrollment_update.face_verified
    if enrollment_update.info_verified is not None:
        enrollment.info_verified = enrollment_update.info_verified
    if enrollment_update.report_status:
        enrollment.report_status = enrollment_update.report_status
        if enrollment_update.report_status == "已报到":
            enrollment.report_date = datetime.now()
    
    enrollment.updated_at = datetime.now()
    db.commit()
    return {"message": "验证成功"}

@router.post("/registration")
def register_semester(
    registration: RegistrationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == registration.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    if not student.is_paid and student.arrears_amount > 0:
        raise HTTPException(status_code=400, detail="请先缴费后再注册")
    
    existing = db.query(Registration).filter(
        Registration.student_id == registration.student_id,
        Registration.academic_year == registration.academic_year,
        Registration.semester == registration.semester
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="该学期已注册")
    
    db_registration = Registration(**registration.dict())
    db_registration.status = "已注册"
    db_registration.register_date = datetime.now()
    db.add(db_registration)
    
    student.is_registered = True
    db.commit()
    db.refresh(db_registration)
    return db_registration

@router.post("/status-change", response_model=StatusChangeResponse)
def apply_status_change(
    status_change: StatusChangeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    student = db.query(Student).filter(Student.id == status_change.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db_status_change = StudentStatusChange(**status_change.dict())
    db_status_change.status = "待审核"
    db_status_change.apply_date = datetime.now().date()
    db.add(db_status_change)
    db.commit()
    db.refresh(db_status_change)
    return db_status_change

@router.put("/status-change/{change_id}/approve")
def approve_status_change(
    change_id: int,
    update: StatusChangeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    status_change = db.query(StudentStatusChange).filter(StudentStatusChange.id == change_id).first()
    if not status_change:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    status_change.status = update.status or "已通过"
    status_change.approve_date = datetime.now().date()
    status_change.approver_id = current_user.id
    
    if status_change.status == "已通过":
        student = db.query(Student).filter(Student.id == status_change.student_id).first()
        if student:
            if status_change.new_status:
                student.status = status_change.new_status
            if status_change.new_college:
                student.college = status_change.new_college
            if status_change.new_major:
                student.major = status_change.new_major
    
    db.commit()
    return {"message": "审核完成"}

@router.get("/statistics/summary")
def get_statistics(db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    total_students = db.query(Student).count()
    registered = db.query(Student).filter(Student.is_registered == True).count()
    paid = db.query(Student).filter(Student.is_paid == True).count()
    arrears = db.query(Student).filter(Student.arrears_amount > 0).count()
    
    by_college = db.query(
        Student.college,
        db.func.count(Student.id)
    ).group_by(Student.college).all()
    
    by_major = db.query(
        Student.major,
        db.func.count(Student.id)
    ).group_by(Student.major).all()
    
    return {
        "total_students": total_students,
        "registered": registered,
        "paid": paid,
        "arrears": arrears,
        "by_college": dict(by_college),
        "by_major": dict(by_major)
    }
