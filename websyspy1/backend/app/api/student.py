from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.core.security import get_current_user
from app import crud
from app.schemas.schemas import (
    ApplicationCreate, ApplicationResponse,
    ExamScoreResponse,
    RecommendationCreate, RecommendationResponse,
    AdjustmentCreate, AdjustmentResponse,
    EnrollmentResponse,
    NoticeResponse,
    FAQCreate, FAQResponse,
    MajorResponse,
    TutorResponse,
    DepartmentResponse
)

router = APIRouter(prefix="/student", tags=["学生"])

@router.get("/")
async def student_dashboard(current_user = Depends(get_current_user)):
    return {"message": "欢迎使用研究生管理系统学生端"}

@router.get("/departments", response_model=List[DepartmentResponse])
def read_departments(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.department.get_multi(db)

@router.get("/majors", response_model=List[MajorResponse])
def read_majors(degree_type: str = None, department_id: int = None, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if degree_type:
        return crud.major.get_by_degree_type(db, degree_type=degree_type)
    if department_id:
        return crud.major.get_by_department(db, department_id=department_id)
    return crud.major.get_multi(db)

@router.get("/tutors", response_model=List[TutorResponse])
def read_tutors(major_id: int = None, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if major_id:
        return crud.tutor.get_by_major(db, major_id=major_id)
    return crud.tutor.get_multi(db)

@router.get("/tutors/{tutor_id}", response_model=TutorResponse)
def read_tutor(tutor_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_tutor = crud.tutor.get(db, id=tutor_id)
    if db_tutor is None:
        raise HTTPException(status_code=404, detail="导师不存在")
    return db_tutor

@router.get("/admission-plans")
def read_admission_plans(year: int = None, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if year:
        return crud.admission_plan.get_by_year(db, year=year)
    return crud.admission_plan.get_published(db)

@router.post("/applications", response_model=ApplicationResponse)
def create_application(application_in: ApplicationCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    application_data = application_in.model_dump()
    application_data["student_id"] = student.id
    return crud.application.create(db=db, obj_in=type('AppIn', (), application_data)())

@router.get("/applications", response_model=List[ApplicationResponse])
def read_my_applications(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return crud.application.get_by_student(db, student_id=student.id)

@router.get("/exam-scores", response_model=List[ExamScoreResponse])
def read_my_scores(exam_type: str = None, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    if exam_type:
        return crud.exam_score.get_by_student_and_type(db, student_id=student.id, exam_type=exam_type)
    return crud.exam_score.get_published_by_student(db, student_id=student.id)

@router.post("/recommendations", response_model=RecommendationResponse)
def create_recommendation(recommendation_in: RecommendationCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    rec_data = recommendation_in.model_dump()
    rec_data["student_id"] = student.id
    return crud.recommendation.create(db=db, obj_in=type('RecIn', (), rec_data)())

@router.get("/recommendations", response_model=List[RecommendationResponse])
def read_my_recommendations(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return crud.recommendation.get_by_student(db, student_id=student.id)

@router.post("/adjustments", response_model=AdjustmentResponse)
def create_adjustment(adjustment_in: AdjustmentCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    adj_data = adjustment_in.model_dump()
    adj_data["student_id"] = student.id
    return crud.adjustment.create(db=db, obj_in=type('AdjIn', (), adj_data)())

@router.get("/adjustments", response_model=List[AdjustmentResponse])
def read_my_adjustments(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return crud.adjustment.get_by_student(db, student_id=student.id)

@router.get("/enrollments", response_model=List[EnrollmentResponse])
def read_my_enrollments(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return crud.enrollment.get_by_student(db, student_id=student.id)

@router.get("/notices", response_model=List[NoticeResponse])
def read_notices(notice_type: str = None, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if notice_type:
        return crud.notice.get_by_type(db, notice_type=notice_type)
    return crud.notice.get_published(db)

@router.get("/notices/{notice_id}", response_model=NoticeResponse)
def read_notice(notice_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    db_notice = crud.notice.get(db, id=notice_id)
    if db_notice is None:
        raise HTTPException(status_code=404, detail="通知不存在")
    crud.notice.increment_view_count(db, notice_id=notice_id)
    return db_notice

@router.post("/faqs", response_model=FAQResponse)
def create_faq(faq_in: FAQCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    faq_data = faq_in.model_dump()
    faq_data["student_id"] = student.id
    return crud.faq.create(db=db, obj_in=type('FaqIn', (), faq_data)())

@router.get("/faqs", response_model=List[FAQResponse])
def read_my_faqs(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    student = crud.student.get_by_user(db, user_id=current_user.id)
    if student is None:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    return crud.faq.get_by_student(db, student_id=student.id)

@router.get("/faqs/public", response_model=List[FAQResponse])
def read_public_faqs(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.faq.get_public(db)

@router.get("/exam-subjects")
def read_exam_subjects(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.exam_subject.get_self_proposed(db)
