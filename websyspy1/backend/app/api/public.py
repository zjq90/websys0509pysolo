from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app import crud
from app.schemas.schemas import (
    DepartmentResponse,
    MajorResponse,
    TutorResponse,
    NoticeResponse,
    FAQResponse
)

router = APIRouter(prefix="/public", tags=["公开接口"])

@router.get("/")
async def public_index():
    return {"message": "研究生管理系统公开接口"}

@router.get("/departments", response_model=List[DepartmentResponse])
def read_departments(db: Session = Depends(get_db)):
    return crud.department.get_multi(db)

@router.get("/majors", response_model=List[MajorResponse])
def read_majors(degree_type: str = None, department_id: int = None, db: Session = Depends(get_db)):
    if degree_type:
        return crud.major.get_by_degree_type(db, degree_type=degree_type)
    if department_id:
        return crud.major.get_by_department(db, department_id=department_id)
    return crud.major.get_multi(db)

@router.get("/tutors", response_model=List[TutorResponse])
def read_tutors(major_id: int = None, db: Session = Depends(get_db)):
    if major_id:
        return crud.tutor.get_by_major(db, major_id=major_id)
    return crud.tutor.get_multi(db)

@router.get("/tutors/{tutor_id}", response_model=TutorResponse)
def read_tutor(tutor_id: int, db: Session = Depends(get_db)):
    return crud.tutor.get(db, id=tutor_id)

@router.get("/admission-plans")
def read_admission_plans(year: int = None, db: Session = Depends(get_db)):
    if year:
        return crud.admission_plan.get_by_year(db, year=year)
    return crud.admission_plan.get_published(db)

@router.get("/notices", response_model=List[NoticeResponse])
def read_notices(notice_type: str = None, db: Session = Depends(get_db)):
    if notice_type:
        return crud.notice.get_by_type(db, notice_type=notice_type)
    return crud.notice.get_published(db)

@router.get("/notices/{notice_id}", response_model=NoticeResponse)
def read_notice(notice_id: int, db: Session = Depends(get_db)):
    db_notice = crud.notice.get(db, id=notice_id)
    if db_notice:
        crud.notice.increment_view_count(db, notice_id=notice_id)
    return db_notice

@router.get("/faqs/public", response_model=List[FAQResponse])
def read_public_faqs(db: Session = Depends(get_db)):
    return crud.faq.get_public(db)

@router.get("/exam-subjects")
def read_exam_subjects(db: Session = Depends(get_db)):
    return crud.exam_subject.get_self_proposed(db)
