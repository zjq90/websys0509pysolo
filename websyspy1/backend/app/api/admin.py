from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.core.security import get_current_user, require_role
from app import crud
from app.schemas.schemas import (
    UserCreate, UserUpdate, UserResponse,
    DepartmentCreate, DepartmentResponse,
    MajorCreate, MajorResponse,
    TutorCreate, TutorResponse,
    StudentCreate, StudentResponse,
    AdmissionPlanCreate, AdmissionPlanResponse,
    ApplicationReview, ApplicationResponse,
    ExamScoreCreate, ExamScoreResponse,
    RetestCreate, RetestResponse,
    RecommendationCreate, RecommendationResponse,
    AdjustmentCreate, AdjustmentResponse,
    EnrollmentCreate, EnrollmentResponse,
    NoticeCreate, NoticeResponse,
    FAQAnswer, FAQResponse,
    ExamSubjectCreate, ExamSubjectResponse
)

router = APIRouter(prefix="/admin", tags=["管理员"])

@router.get("/")
async def admin_dashboard(current_user = Depends(require_role("admin"))):
    return {"message": "欢迎使用研究生管理系统管理员后台"}

@router.post("/users", response_model=UserResponse)
def create_user(user_in: UserCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_user = crud.user.get_by_username(db, username=user_in.username)
    if db_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    return crud.user.create(db=db, obj_in=user_in)

@router.get("/users", response_model=List[UserResponse])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    users = crud.user.get_multi(db, skip=skip, limit=limit)
    return users

@router.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_user = crud.user.get(db, id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="用户不存在")
    return db_user

@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_user = crud.user.get(db, id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="用户不存在")
    return crud.user.update(db=db, db_obj=db_user, obj_in=user_in)

@router.post("/departments", response_model=DepartmentResponse)
def create_department(department_in: DepartmentCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.department.create(db=db, obj_in=department_in)

@router.get("/departments", response_model=List[DepartmentResponse])
def read_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.department.get_multi(db, skip=skip, limit=limit)

@router.post("/majors", response_model=MajorResponse)
def create_major(major_in: MajorCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.major.create(db=db, obj_in=major_in)

@router.get("/majors", response_model=List[MajorResponse])
def read_majors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.major.get_multi(db, skip=skip, limit=limit)

@router.post("/tutors", response_model=TutorResponse)
def create_tutor(tutor_in: TutorCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.tutor.create(db=db, obj_in=tutor_in)

@router.get("/tutors", response_model=List[TutorResponse])
def read_tutors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.tutor.get_multi(db, skip=skip, limit=limit)

@router.post("/students", response_model=StudentResponse)
def create_student(student_in: StudentCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.student.create(db=db, obj_in=student_in)

@router.get("/students", response_model=List[StudentResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.student.get_multi(db, skip=skip, limit=limit)

@router.post("/admission-plans", response_model=AdmissionPlanResponse)
def create_admission_plan(plan_in: AdmissionPlanCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.admission_plan.create(db=db, obj_in=plan_in)

@router.get("/admission-plans", response_model=List[AdmissionPlanResponse])
def read_admission_plans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.admission_plan.get_multi(db, skip=skip, limit=limit)

@router.get("/applications", response_model=List[ApplicationResponse])
def read_applications(status: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    if status:
        return crud.application.get_by_status(db, status=status)
    return crud.application.get_multi(db, skip=skip, limit=limit)

@router.put("/applications/{application_id}/review", response_model=ApplicationResponse)
def review_application(application_id: int, review_in: ApplicationReview, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_application = crud.application.get(db, id=application_id)
    if db_application is None:
        raise HTTPException(status_code=404, detail="申请不存在")
    return crud.application.review(db=db, db_obj=db_application, obj_in=review_in, reviewer_id=current_user.id)

@router.post("/exam-scores", response_model=ExamScoreResponse)
def create_exam_score(score_in: ExamScoreCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.exam_score.create(db=db, obj_in=score_in)

@router.get("/exam-scores", response_model=List[ExamScoreResponse])
def read_exam_scores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.exam_score.get_multi(db, skip=skip, limit=limit)

@router.post("/retests", response_model=RetestResponse)
def create_retest(retest_in: RetestCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.retest.create(db=db, obj_in=retest_in)

@router.get("/retests", response_model=List[RetestResponse])
def read_retests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.retest.get_multi(db, skip=skip, limit=limit)

@router.get("/recommendations", response_model=List[RecommendationResponse])
def read_recommendations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.recommendation.get_multi(db, skip=skip, limit=limit)

@router.get("/adjustments", response_model=List[AdjustmentResponse])
def read_adjustments(status: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    if status:
        return crud.adjustment.get_by_status(db, status=status)
    return crud.adjustment.get_multi(db, skip=skip, limit=limit)

@router.put("/adjustments/{adjustment_id}/review")
def review_adjustment(adjustment_id: int, status: str, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_adjustment = crud.adjustment.get(db, id=adjustment_id)
    if db_adjustment is None:
        raise HTTPException(status_code=404, detail="调剂申请不存在")
    db_adjustment.status = status
    db.commit()
    db.refresh(db_adjustment)
    return db_adjustment

@router.post("/enrollments", response_model=EnrollmentResponse)
def create_enrollment(enrollment_in: EnrollmentCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.enrollment.create(db=db, obj_in=enrollment_in)

@router.get("/enrollments", response_model=List[EnrollmentResponse])
def read_enrollments(status: str = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    if status:
        return crud.enrollment.get_by_status(db, status=status)
    return crud.enrollment.get_multi(db, skip=skip, limit=limit)

@router.post("/notices", response_model=NoticeResponse)
def create_notice(notice_in: NoticeCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    notice_data = notice_in.model_dump()
    notice_data["publisher_id"] = current_user.id
    return crud.notice.create(db=db, obj_in=type('NoticeIn', (), notice_data)())

@router.get("/notices", response_model=List[NoticeResponse])
def read_notices(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.notice.get_multi(db, skip=skip, limit=limit)

@router.get("/faqs/pending", response_model=List[FAQResponse])
def read_pending_faqs(db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.faq.get_pending(db)

@router.put("/faqs/{faq_id}/answer", response_model=FAQResponse)
def answer_faq(faq_id: int, answer_in: FAQAnswer, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    db_faq = crud.faq.get(db, id=faq_id)
    if db_faq is None:
        raise HTTPException(status_code=404, detail="问题不存在")
    return crud.faq.answer(db=db, db_obj=db_faq, obj_in=answer_in, answerer_id=current_user.id)

@router.post("/exam-subjects", response_model=ExamSubjectResponse)
def create_exam_subject(subject_in: ExamSubjectCreate, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.exam_subject.create(db=db, obj_in=subject_in)

@router.get("/exam-subjects", response_model=List[ExamSubjectResponse])
def read_exam_subjects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user = Depends(require_role("admin"))):
    return crud.exam_subject.get_multi(db, skip=skip, limit=limit)
