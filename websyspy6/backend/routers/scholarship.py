from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from ..database.database import get_db
from ..database.models import User, Student, ScholarshipType, ScholarshipApplication, StipendType, StipendApplication
from ..schemas.scholarship_schemas import (
    ScholarshipTypeCreate, ScholarshipTypeUpdate, ScholarshipTypeResponse,
    ScholarshipApplicationCreate, ScholarshipApplicationReview, ScholarshipApplicationResponse,
    StipendTypeCreate, StipendTypeUpdate, StipendTypeResponse,
    StipendApplicationCreate, StipendApplicationReview, StipendApplicationResponse
)
from ..core.security import get_current_active_user, require_role
import os

router = APIRouter(prefix="/api/scholarship", tags=["奖助管理"])


@router.post("/types", response_model=ScholarshipTypeResponse)
def create_scholarship_type(
    scholarship_type: ScholarshipTypeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_type = ScholarshipType(**scholarship_type.dict())
    db.add(db_type)
    db.commit()
    db.refresh(db_type)
    return db_type


@router.get("/types", response_model=List[ScholarshipTypeResponse])
def get_scholarship_types(
    skip: int = 0,
    limit: int = 100,
    is_active: bool = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(ScholarshipType)
    if is_active is not None:
        query = query.filter(ScholarshipType.is_active == is_active)
    return query.offset(skip).limit(limit).all()


@router.get("/types/{type_id}", response_model=ScholarshipTypeResponse)
def get_scholarship_type(
    type_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_type = db.query(ScholarshipType).filter(ScholarshipType.id == type_id).first()
    if not db_type:
        raise HTTPException(status_code=404, detail="奖学金类型不存在")
    return db_type


@router.put("/types/{type_id}", response_model=ScholarshipTypeResponse)
def update_scholarship_type(
    type_id: int,
    scholarship_type: ScholarshipTypeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_type = db.query(ScholarshipType).filter(ScholarshipType.id == type_id).first()
    if not db_type:
        raise HTTPException(status_code=404, detail="奖学金类型不存在")
    
    for key, value in scholarship_type.dict(exclude_unset=True).items():
        setattr(db_type, key, value)
    
    db.commit()
    db.refresh(db_type)
    return db_type


@router.post("/applications", response_model=ScholarshipApplicationResponse)
def create_scholarship_application(
    application: ScholarshipApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    existing = db.query(ScholarshipApplication).filter(
        ScholarshipApplication.student_id == student.id,
        ScholarshipApplication.scholarship_type_id == application.scholarship_type_id,
        ScholarshipApplication.status.in_(["待审核", "已通过"])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="已申请过该奖学金")
    
    db_application = ScholarshipApplication(
        student_id=student.id,
        **application.dict()
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/applications", response_model=List[ScholarshipApplicationResponse])
def get_scholarship_applications(
    status: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        query = db.query(ScholarshipApplication).filter(ScholarshipApplication.student_id == student.id)
    else:
        query = db.query(ScholarshipApplication)
    
    if status:
        query = query.filter(ScholarshipApplication.status == status)
    
    return query.all()


@router.put("/applications/{app_id}/review", response_model=ScholarshipApplicationResponse)
def review_scholarship_application(
    app_id: int,
    review: ScholarshipApplicationReview,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(ScholarshipApplication).filter(ScholarshipApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    db_app.status = review.status
    db_app.review_comment = review.review_comment
    db_app.review_date = datetime.now()
    db_app.reviewer_id = current_user.id
    
    db.commit()
    db.refresh(db_app)
    return db_app


@router.post("/stipend/types", response_model=StipendTypeResponse)
def create_stipend_type(
    stipend_type: StipendTypeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_type = StipendType(**stipend_type.dict())
    db.add(db_type)
    db.commit()
    db.refresh(db_type)
    return db_type


@router.get("/stipend/types", response_model=List[StipendTypeResponse])
def get_stipend_types(
    skip: int = 0,
    limit: int = 100,
    is_active: bool = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(StipendType)
    if is_active is not None:
        query = query.filter(StipendType.is_active == is_active)
    return query.offset(skip).limit(limit).all()


@router.put("/stipend/types/{type_id}", response_model=StipendTypeResponse)
def update_stipend_type(
    type_id: int,
    stipend_type: StipendTypeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_type = db.query(StipendType).filter(StipendType.id == type_id).first()
    if not db_type:
        raise HTTPException(status_code=404, detail="助学金类型不存在")
    
    for key, value in stipend_type.dict(exclude_unset=True).items():
        setattr(db_type, key, value)
    
    db.commit()
    db.refresh(db_type)
    return db_type


@router.post("/stipend/applications", response_model=StipendApplicationResponse)
def create_stipend_application(
    application: StipendApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("student"))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    existing = db.query(StipendApplication).filter(
        StipendApplication.student_id == student.id,
        StipendApplication.stipend_type_id == application.stipend_type_id,
        StipendApplication.status.in_(["待审核", "已通过"])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="已申请过该助学金")
    
    db_application = StipendApplication(
        student_id=student.id,
        **application.dict()
    )
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application


@router.get("/stipend/applications", response_model=List[StipendApplicationResponse])
def get_stipend_applications(
    status: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        query = db.query(StipendApplication).filter(StipendApplication.student_id == student.id)
    else:
        query = db.query(StipendApplication)
    
    if status:
        query = query.filter(StipendApplication.status == status)
    
    return query.all()


@router.put("/stipend/applications/{app_id}/review", response_model=StipendApplicationResponse)
def review_stipend_application(
    app_id: int,
    review: StipendApplicationReview,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    db_app = db.query(StipendApplication).filter(StipendApplication.id == app_id).first()
    if not db_app:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    db_app.status = review.status
    db_app.review_comment = review.review_comment
    db_app.review_date = datetime.now()
    db_app.reviewer_id = current_user.id
    
    db.commit()
    db.refresh(db_app)
    return db_app
