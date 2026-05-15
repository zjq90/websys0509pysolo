from sqlalchemy.orm import Session
from typing import List, Optional, Type, TypeVar, Dict, Any
from datetime import datetime
import hashlib
from passlib.context import CryptContext
from app.models.models import (
    User, Department, Major, Tutor, Student, AdmissionPlan,
    Application, ExamScore, Retest, Recommendation, Adjustment,
    Enrollment, Notice, FAQ, ExamSubject
)
from app.schemas.schemas import (
    UserCreate, UserUpdate, DepartmentCreate, MajorCreate, TutorCreate,
    StudentCreate, AdmissionPlanCreate, ApplicationCreate, ApplicationReview,
    ExamScoreCreate, RetestCreate, RecommendationCreate, AdjustmentCreate,
    EnrollmentCreate, NoticeCreate, FAQCreate, FAQAnswer, ExamSubjectCreate
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def _process_password(password: str) -> str:
    if len(password.encode('utf-8')) > 72:
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    return password

def get_password_hash(password: str) -> str:
    processed_password = _process_password(password)
    return pwd_context.hash(processed_password)

ModelType = TypeVar("ModelType")

class CRUDBase:
    def __init__(self, model: Type[ModelType]):
        self.model = model
    
    def get(self, db: Session, id: int) -> Optional[ModelType]:
        return db.query(self.model).filter(self.model.id == id).first()
    
    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[ModelType]:
        return db.query(self.model).offset(skip).limit(limit).all()
    
    def create(self, db: Session, obj_in: Any) -> ModelType:
        obj_data = obj_in.model_dump() if hasattr(obj_in, 'model_dump') else dict(obj_in)
        db_obj = self.model(**obj_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def update(self, db: Session, *, db_obj: ModelType, obj_in: Any) -> ModelType:
        obj_data = obj_in.model_dump(exclude_unset=True) if hasattr(obj_in, 'model_dump') else dict(obj_in)
        for field, value in obj_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def remove(self, db: Session, *, id: int) -> ModelType:
        obj = db.query(self.model).get(id)
        db.delete(obj)
        db.commit()
        return obj

class CRUDUser(CRUDBase):
    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()
    
    def create(self, db: Session, obj_in: UserCreate) -> User:
        obj_data = obj_in.model_dump()
        obj_data["password"] = get_password_hash(obj_data["password"])
        db_obj = User(**obj_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def get_by_role(self, db: Session, role: str) -> List[User]:
        return db.query(User).filter(User.role == role).all()

class CRUDDepartment(CRUDBase):
    def get_by_code(self, db: Session, code: str) -> Optional[Department]:
        return db.query(Department).filter(Department.code == code).first()

class CRUDMajor(CRUDBase):
    def get_by_code(self, db: Session, code: str) -> Optional[Major]:
        return db.query(Major).filter(Major.code == code).first()
    
    def get_by_department(self, db: Session, department_id: int) -> List[Major]:
        return db.query(Major).filter(Major.department_id == department_id).all()
    
    def get_by_degree_type(self, db: Session, degree_type: str) -> List[Major]:
        return db.query(Major).filter(Major.degree_type == degree_type).all()

class CRUDTutor(CRUDBase):
    def get_by_user(self, db: Session, user_id: int) -> Optional[Tutor]:
        return db.query(Tutor).filter(Tutor.user_id == user_id).first()
    
    def get_by_major(self, db: Session, major_id: int) -> List[Tutor]:
        return db.query(Tutor).filter(Tutor.major_id == major_id, Tutor.is_active == True).all()

class CRUDStudent(CRUDBase):
    def get_by_user(self, db: Session, user_id: int) -> Optional[Student]:
        return db.query(Student).filter(Student.user_id == user_id).first()
    
    def get_by_student_number(self, db: Session, student_number: str) -> Optional[Student]:
        return db.query(Student).filter(Student.student_number == student_number).first()

class CRUDAdmissionPlan(CRUDBase):
    def get_by_year(self, db: Session, year: int) -> List[AdmissionPlan]:
        return db.query(AdmissionPlan).filter(AdmissionPlan.year == year).all()
    
    def get_by_major_and_year(self, db: Session, major_id: int, year: int) -> List[AdmissionPlan]:
        return db.query(AdmissionPlan).filter(
            AdmissionPlan.major_id == major_id,
            AdmissionPlan.year == year
        ).all()
    
    def get_published(self, db: Session) -> List[AdmissionPlan]:
        return db.query(AdmissionPlan).filter(AdmissionPlan.is_published == True).all()

class CRUDApplication(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[Application]:
        return db.query(Application).filter(Application.student_id == student_id).all()
    
    def get_by_status(self, db: Session, status: str) -> List[Application]:
        return db.query(Application).filter(Application.application_status == status).all()
    
    def review(self, db: Session, *, db_obj: Application, obj_in: ApplicationReview, reviewer_id: int) -> Application:
        obj_data = obj_in.model_dump()
        obj_data["review_time"] = datetime.now()
        obj_data["reviewer_id"] = reviewer_id
        for field, value in obj_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

class CRUDExamScore(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[ExamScore]:
        return db.query(ExamScore).filter(ExamScore.student_id == student_id).all()
    
    def get_by_student_and_type(self, db: Session, student_id: int, exam_type: str) -> List[ExamScore]:
        return db.query(ExamScore).filter(
            ExamScore.student_id == student_id,
            ExamScore.exam_type == exam_type
        ).all()
    
    def get_published_by_student(self, db: Session, student_id: int) -> List[ExamScore]:
        return db.query(ExamScore).filter(
            ExamScore.student_id == student_id,
            ExamScore.is_published == True
        ).all()

class CRUDRetest(CRUDBase):
    def get_by_application(self, db: Session, application_id: int) -> Optional[Retest]:
        return db.query(Retest).filter(Retest.application_id == application_id).first()

class CRUDRecommendation(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[Recommendation]:
        return db.query(Recommendation).filter(Recommendation.student_id == student_id).all()
    
    def get_by_type(self, db: Session, recommendation_type: str) -> List[Recommendation]:
        return db.query(Recommendation).filter(Recommendation.recommendation_type == recommendation_type).all()

class CRUDAdjustment(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[Adjustment]:
        return db.query(Adjustment).filter(Adjustment.student_id == student_id).all()
    
    def get_by_status(self, db: Session, status: str) -> List[Adjustment]:
        return db.query(Adjustment).filter(Adjustment.status == status).all()

class CRUDEnrollment(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[Enrollment]:
        return db.query(Enrollment).filter(Enrollment.student_id == student_id).all()
    
    def get_by_major(self, db: Session, major_id: int) -> List[Enrollment]:
        return db.query(Enrollment).filter(Enrollment.major_id == major_id).all()
    
    def get_by_status(self, db: Session, status: str) -> List[Enrollment]:
        return db.query(Enrollment).filter(Enrollment.enrollment_status == status).all()

class CRUDNotice(CRUDBase):
    def get_published(self, db: Session) -> List[Notice]:
        return db.query(Notice).filter(Notice.is_published == True).order_by(Notice.publish_time.desc()).all()
    
    def get_by_type(self, db: Session, notice_type: str) -> List[Notice]:
        return db.query(Notice).filter(Notice.notice_type == notice_type).all()
    
    def increment_view_count(self, db: Session, notice_id: int) -> None:
        notice = db.query(Notice).filter(Notice.id == notice_id).first()
        if notice:
            notice.view_count += 1
            db.commit()

class CRUDFAQ(CRUDBase):
    def get_by_student(self, db: Session, student_id: int) -> List[FAQ]:
        return db.query(FAQ).filter(FAQ.student_id == student_id).all()
    
    def get_public(self, db: Session) -> List[FAQ]:
        return db.query(FAQ).filter(FAQ.is_public == True, FAQ.status == "answered").all()
    
    def get_pending(self, db: Session) -> List[FAQ]:
        return db.query(FAQ).filter(FAQ.status == "pending").all()
    
    def answer(self, db: Session, *, db_obj: FAQ, obj_in: FAQAnswer, answerer_id: int) -> FAQ:
        obj_data = obj_in.model_dump()
        obj_data["answer_time"] = datetime.now()
        obj_data["answerer_id"] = answerer_id
        obj_data["status"] = "answered"
        for field, value in obj_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

class CRUDExamSubject(CRUDBase):
    def get_by_code(self, db: Session, subject_code: str) -> Optional[ExamSubject]:
        return db.query(ExamSubject).filter(ExamSubject.subject_code == subject_code).first()
    
    def get_self_proposed(self, db: Session) -> List[ExamSubject]:
        return db.query(ExamSubject).filter(ExamSubject.is_self_proposed == True).all()

user = CRUDUser(User)
department = CRUDDepartment(Department)
major = CRUDMajor(Major)
tutor = CRUDTutor(Tutor)
student = CRUDStudent(Student)
admission_plan = CRUDAdmissionPlan(AdmissionPlan)
application = CRUDApplication(Application)
exam_score = CRUDExamScore(ExamScore)
retest = CRUDRetest(Retest)
recommendation = CRUDRecommendation(Recommendation)
adjustment = CRUDAdjustment(Adjustment)
enrollment = CRUDEnrollment(Enrollment)
notice = CRUDNotice(Notice)
faq = CRUDFAQ(FAQ)
exam_subject = CRUDExamSubject(ExamSubject)
