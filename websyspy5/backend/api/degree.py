
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from database.session import get_db
from database.models import DegreeApplication, Student, User, DegreeSetting, CertificateTemplate
from schemas.schemas import (
    DegreeApplicationCreate, DegreeApplicationUpdate, DegreeApplicationResponse,
    DegreeApplicationStatus, DegreeSettingCreate, DegreeSettingResponse,
    CertificateTemplateCreate, CertificateTemplateResponse, UserRole
)
from core.security import require_role, get_current_active_user

router = APIRouter(prefix="/degree", tags=["学位管理"])


@router.post("/applications", response_model=DegreeApplicationResponse, status_code=status.HTTP_201_CREATED)
def create_degree_application(
    application: DegreeApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT, UserRole.ADMIN]))
):
    existing = db.query(DegreeApplication).filter(DegreeApplication.student_id == application.student_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="该学生已提交学位申请")
    
    db_application = DegreeApplication(**application.dict())
    db_application.application_date = date.today()
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/applications", response_model=List[DegreeApplicationResponse])
def get_degree_applications(
    skip: int = 0,
    limit: int = 100,
    student_id: Optional[int] = None,
    status: Optional[DegreeApplicationStatus] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(DegreeApplication)
    if student_id:
        query = query.filter(DegreeApplication.student_id == student_id)
    if status:
        query = query.filter(DegreeApplication.status == status)
    
    applications = query.offset(skip).limit(limit).all()
    return applications


@router.get("/applications/my-application")
def get_my_degree_application(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT]))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="未找到学生信息")
    
    application = db.query(DegreeApplication).filter(DegreeApplication.student_id == student.id).first()
    return application


@router.get("/applications/{application_id}", response_model=DegreeApplicationResponse)
def get_degree_application(
    application_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    return application


@router.put("/applications/{application_id}", response_model=DegreeApplicationResponse)
def update_degree_application(
    application_id: int,
    application_update: DegreeApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    
    update_data = application_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_application, key, value)
    
    db.commit()
    db.refresh(db_application)
    return db_application


@router.post("/applications/{application_id}/auto-audit")
def auto_audit_degree_application(
    application_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    
    passed = True
    comment = "自动审核通过"
    
    student = db_application.student
    if student and not student.is_graduated:
        passed = False
        comment = "学生未毕业，自动审核不通过"
    
    if student and student.theses:
        thesis = student.theses[0]
        if thesis.status != "approved":
            passed = False
            comment = "论文未通过审核，自动审核不通过"
    
    db_application.auto_audit_passed = passed
    db_application.auto_audit_comment = comment
    
    if passed:
        db_application.status = DegreeApplicationStatus.AUTO_APPROVED
    else:
        db_application.status = DegreeApplicationStatus.COLLEGE_REVIEW
    
    db.commit()
    return {"passed": passed, "comment": comment}


@router.post("/applications/{application_id}/college-review")
def college_review_degree_application(
    application_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.COLLEGE_ADMIN, UserRole.ADMIN]))
):
    db_application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    
    db_application.college_review_date = date.today()
    db_application.college_reviewer = current_user.username
    db_application.college_review_comment = comment
    
    if approved:
        db_application.status = DegreeApplicationStatus.UNIVERSITY_REVIEW
    else:
        db_application.status = DegreeApplicationStatus.REJECTED
    
    db.commit()
    return {"message": "学院审核完成"}


@router.post("/applications/{application_id}/university-review")
def university_review_degree_application(
    application_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    
    db_application.university_review_date = date.today()
    db_application.university_reviewer = current_user.username
    db_application.university_review_comment = comment
    
    if approved:
        db_application.status = DegreeApplicationStatus.AWARDED
        db_application.award_date = date.today()
        
        student = db_application.student
        if student:
            student.is_degree_awarded = True
            student.degree_awarded_date = date.today()
    else:
        db_application.status = DegreeApplicationStatus.REJECTED
    
    db.commit()
    return {"message": "学校审核完成"}


@router.post("/applications/{application_id}/generate-certificate")
def generate_certificate(
    application_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_application = db.query(DegreeApplication).filter(DegreeApplication.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=404, detail="学位申请不存在")
    
    if db_application.status != DegreeApplicationStatus.AWARDED:
        raise HTTPException(status_code=400, detail="学位申请未授予，无法生成证书")
    
    student = db_application.student
    if student:
        certificate_no = f"DEG{date.today().year}{student.student_id:0>10}"
        student.degree_certificate_no = certificate_no
    
    db_application.certificate_generated = True
    db_application.certificate_generate_date = date.today()
    
    db.commit()
    return {"message": "学位证书生成成功", "certificate_no": student.degree_certificate_no if student else None}


@router.post("/applications/batch-export-dbf")
def batch_export_dbf(
    student_ids: List[int],
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    applications = db.query(DegreeApplication).filter(
        DegreeApplication.student_id.in_(student_ids),
        DegreeApplication.status == DegreeApplicationStatus.AWARDED
    ).all()
    
    export_data = []
    for app in applications:
        student = app.student
        export_data.append({
            "XH": student.student_id if student else "",
            "XM": student.name if student else "",
            "XBM": student.gender if student else "",
            "YXDM": str(student.college_id) if student and student.college else "",
            "ZYDM": str(student.major_id) if student and student.major else "",
            "XWXH": student.degree_certificate_no if student else "",
            "SXRQ": app.award_date.isoformat() if app.award_date else "",
            "ZSLX": app.degree_type
        })
    
    return {"data": export_data, "count": len(export_data)}


@router.get("/settings", response_model=List[DegreeSettingResponse])
def get_degree_settings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    settings = db.query(DegreeSetting).all()
    return settings


@router.post("/settings", response_model=DegreeSettingResponse)
def create_degree_setting(
    setting: DegreeSettingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    existing = db.query(DegreeSetting).filter(DegreeSetting.setting_key == setting.setting_key).first()
    if existing:
        raise HTTPException(status_code=400, detail="该设置键已存在")
    
    db_setting = DegreeSetting(**setting.dict())
    db.add(db_setting)
    db.commit()
    db.refresh(db_setting)
    return db_setting


@router.get("/certificate-templates", response_model=List[CertificateTemplateResponse])
def get_certificate_templates(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    templates = db.query(CertificateTemplate).all()
    return templates


@router.post("/certificate-templates", response_model=CertificateTemplateResponse)
def create_certificate_template(
    template: CertificateTemplateCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_template = CertificateTemplate(**template.dict())
    db.add(db_template)
    db.commit()
    db.refresh(db_template)
    return db_template
