from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import List, Optional
from . import models, schemas, auth


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100, role: Optional[str] = None):
    query = db.query(models.User)
    if role:
        query = query.filter(models.User.role == role)
    return query.offset(skip).limit(limit).all()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        password_hash=hashed_password,
        email=user.email,
        phone=user.phone,
        role=user.role,
        real_name=user.real_name
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):
    db_user = get_user(db, user_id)
    if db_user:
        update_data = user_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int):
    db_user = get_user(db, user_id)
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user


def get_department(db: Session, dept_id: int):
    return db.query(models.Department).filter(models.Department.id == dept_id).first()


def get_department_by_code(db: Session, code: str):
    return db.query(models.Department).filter(models.Department.code == code).first()


def get_departments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Department).offset(skip).limit(limit).all()


def create_department(db: Session, dept: schemas.DepartmentCreate):
    db_dept = models.Department(**dept.dict())
    db.add(db_dept)
    db.commit()
    db.refresh(db_dept)
    return db_dept


def update_department(db: Session, dept_id: int, dept_update: schemas.DepartmentCreate):
    db_dept = get_department(db, dept_id)
    if db_dept:
        update_data = dept_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_dept, key, value)
        db.commit()
        db.refresh(db_dept)
    return db_dept


def delete_department(db: Session, dept_id: int):
    db_dept = get_department(db, dept_id)
    if db_dept:
        db.delete(db_dept)
        db.commit()
    return db_dept


def get_supervisor(db: Session, supervisor_id: int):
    return db.query(models.Supervisor).filter(models.Supervisor.id == supervisor_id).first()


def get_supervisor_by_employee_id(db: Session, employee_id: str):
    return db.query(models.Supervisor).filter(models.Supervisor.employee_id == employee_id).first()


def get_supervisors(db: Session, skip: int = 0, limit: int = 100, dept_id: Optional[int] = None):
    query = db.query(models.Supervisor)
    if dept_id:
        query = query.filter(models.Supervisor.department_id == dept_id)
    return query.offset(skip).limit(limit).all()


def get_showcase_supervisors(db: Session):
    return db.query(models.Supervisor).filter(models.Supervisor.is_showcase == True).all()


def create_supervisor(db: Session, supervisor: schemas.SupervisorCreate):
    db_supervisor = models.Supervisor(**supervisor.dict())
    db.add(db_supervisor)
    db.commit()
    db.refresh(db_supervisor)
    return db_supervisor


def update_supervisor(db: Session, supervisor_id: int, supervisor_update: schemas.SupervisorUpdate):
    db_supervisor = get_supervisor(db, supervisor_id)
    if db_supervisor:
        update_data = supervisor_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_supervisor, key, value)
        db.commit()
        db.refresh(db_supervisor)
    return db_supervisor


def delete_supervisor(db: Session, supervisor_id: int):
    db_supervisor = get_supervisor(db, supervisor_id)
    if db_supervisor:
        db.delete(db_supervisor)
        db.commit()
    return db_supervisor


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def get_student_by_student_id(db: Session, student_id: str):
    return db.query(models.Student).filter(models.Student.student_id == student_id).first()


def get_students(db: Session, skip: int = 0, limit: int = 100, dept_id: Optional[int] = None, grade: Optional[str] = None):
    query = db.query(models.Student)
    if dept_id:
        query = query.filter(models.Student.department_id == dept_id)
    if grade:
        query = query.filter(models.Student.grade == grade)
    return query.offset(skip).limit(limit).all()


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student_id: int, student_update: schemas.StudentUpdate):
    db_student = get_student(db, student_id)
    if db_student:
        update_data = student_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_student, key, value)
        db.commit()
        db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student


def get_selection_schedule(db: Session, schedule_id: int):
    return db.query(models.SelectionSchedule).filter(models.SelectionSchedule.id == schedule_id).first()


def get_selection_schedules(db: Session, skip: int = 0, limit: int = 100, academic_year: Optional[str] = None):
    query = db.query(models.SelectionSchedule)
    if academic_year:
        query = query.filter(models.SelectionSchedule.academic_year == academic_year)
    return query.offset(skip).limit(limit).all()


def create_selection_schedule(db: Session, schedule: schemas.SelectionScheduleCreate, created_by: int):
    db_schedule = models.SelectionSchedule(**schedule.dict(), created_by=created_by)
    db.add(db_schedule)
    db.commit()
    db.refresh(db_schedule)
    return db_schedule


def update_selection_schedule(db: Session, schedule_id: int, schedule_update: schemas.SelectionScheduleUpdate):
    db_schedule = get_selection_schedule(db, schedule_id)
    if db_schedule:
        update_data = schedule_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_schedule, key, value)
        db.commit()
        db.refresh(db_schedule)
    return db_schedule


def delete_selection_schedule(db: Session, schedule_id: int):
    db_schedule = get_selection_schedule(db, schedule_id)
    if db_schedule:
        db.delete(db_schedule)
        db.commit()
    return db_schedule


def get_selection(db: Session, selection_id: int):
    return db.query(models.Selection).filter(models.Selection.id == selection_id).first()


def get_selections(db: Session, skip: int = 0, limit: int = 100, schedule_id: Optional[int] = None,
                   student_id: Optional[int] = None, supervisor_id: Optional[int] = None, status: Optional[str] = None):
    query = db.query(models.Selection)
    if schedule_id:
        query = query.filter(models.Selection.schedule_id == schedule_id)
    if student_id:
        query = query.filter(models.Selection.student_id == student_id)
    if supervisor_id:
        query = query.filter(models.Selection.supervisor_id == supervisor_id)
    if status:
        query = query.filter(models.Selection.final_status == status)
    return query.offset(skip).limit(limit).all()


def create_selection(db: Session, selection: schemas.SelectionCreate):
    db_selection = models.Selection(**selection.dict())
    db.add(db_selection)
    db.commit()
    db.refresh(db_selection)
    return db_selection


def update_selection(db: Session, selection_id: int, selection_update: schemas.SelectionUpdate):
    db_selection = get_selection(db, selection_id)
    if db_selection:
        update_data = selection_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_selection, key, value)
        db.commit()
        db.refresh(db_selection)
    return db_selection


def delete_selection(db: Session, selection_id: int):
    db_selection = get_selection(db, selection_id)
    if db_selection:
        db.delete(db_selection)
        db.commit()
    return db_selection


def get_supervision(db: Session, supervision_id: int):
    return db.query(models.Supervision).filter(models.Supervision.id == supervision_id).first()


def get_supervisions(db: Session, skip: int = 0, limit: int = 100, student_id: Optional[int] = None,
                     supervisor_id: Optional[int] = None, status: Optional[str] = None):
    query = db.query(models.Supervision)
    if student_id:
        query = query.filter(models.Supervision.student_id == student_id)
    if supervisor_id:
        query = query.filter(models.Supervision.supervisor_id == supervisor_id)
    if status:
        query = query.filter(models.Supervision.status == status)
    return query.offset(skip).limit(limit).all()


def create_supervision(db: Session, supervision: schemas.SupervisionCreate):
    db_supervision = models.Supervision(**supervision.dict())
    db.add(db_supervision)
    db.commit()
    db.refresh(db_supervision)
    return db_supervision


def update_supervision(db: Session, supervision_id: int, supervision_update: schemas.SupervisionUpdate):
    db_supervision = get_supervision(db, supervision_id)
    if db_supervision:
        update_data = supervision_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_supervision, key, value)
        db.commit()
        db.refresh(db_supervision)
    return db_supervision


def delete_supervision(db: Session, supervision_id: int):
    db_supervision = get_supervision(db, supervision_id)
    if db_supervision:
        db.delete(db_supervision)
        db.commit()
    return db_supervision


def get_supervisor_evaluation(db: Session, eval_id: int):
    return db.query(models.SupervisorEvaluation).filter(models.SupervisorEvaluation.id == eval_id).first()


def get_supervisor_evaluations(db: Session, skip: int = 0, limit: int = 100, supervisor_id: Optional[int] = None,
                               evaluation_year: Optional[str] = None):
    query = db.query(models.SupervisorEvaluation)
    if supervisor_id:
        query = query.filter(models.SupervisorEvaluation.supervisor_id == supervisor_id)
    if evaluation_year:
        query = query.filter(models.SupervisorEvaluation.evaluation_year == evaluation_year)
    return query.offset(skip).limit(limit).all()


def create_supervisor_evaluation(db: Session, evaluation: schemas.SupervisorEvaluationCreate):
    db_evaluation = models.SupervisorEvaluation(**evaluation.dict())
    db.add(db_evaluation)
    db.commit()
    db.refresh(db_evaluation)
    return db_evaluation


def update_supervisor_evaluation(db: Session, eval_id: int, eval_update: schemas.SupervisorEvaluationUpdate):
    db_evaluation = get_supervisor_evaluation(db, eval_id)
    if db_evaluation:
        update_data = eval_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_evaluation, key, value)
        db.commit()
        db.refresh(db_evaluation)
    return db_evaluation


def delete_supervisor_evaluation(db: Session, eval_id: int):
    db_evaluation = get_supervisor_evaluation(db, eval_id)
    if db_evaluation:
        db.delete(db_evaluation)
        db.commit()
    return db_evaluation


def get_supervisor_training(db: Session, training_id: int):
    return db.query(models.SupervisorTraining).filter(models.SupervisorTraining.id == training_id).first()


def get_supervisor_trainings(db: Session, skip: int = 0, limit: int = 100, supervisor_id: Optional[int] = None):
    query = db.query(models.SupervisorTraining)
    if supervisor_id:
        query = query.filter(models.SupervisorTraining.supervisor_id == supervisor_id)
    return query.offset(skip).limit(limit).all()


def create_supervisor_training(db: Session, training: schemas.SupervisorTrainingCreate):
    db_training = models.SupervisorTraining(**training.dict())
    db.add(db_training)
    db.commit()
    db.refresh(db_training)
    return db_training


def update_supervisor_training(db: Session, training_id: int, training_update: schemas.SupervisorTrainingUpdate):
    db_training = get_supervisor_training(db, training_id)
    if db_training:
        update_data = training_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_training, key, value)
        db.commit()
        db.refresh(db_training)
    return db_training


def delete_supervisor_training(db: Session, training_id: int):
    db_training = get_supervisor_training(db, training_id)
    if db_training:
        db.delete(db_training)
        db.commit()
    return db_training


def get_defense(db: Session, defense_id: int):
    return db.query(models.Defense).filter(models.Defense.id == defense_id).first()


def get_defenses(db: Session, skip: int = 0, limit: int = 100, student_id: Optional[int] = None,
                 defense_type: Optional[str] = None, status: Optional[str] = None):
    query = db.query(models.Defense)
    if student_id:
        query = query.filter(models.Defense.student_id == student_id)
    if defense_type:
        query = query.filter(models.Defense.defense_type == defense_type)
    if status:
        query = query.filter(models.Defense.status == status)
    return query.offset(skip).limit(limit).all()


def create_defense(db: Session, defense: schemas.DefenseCreate):
    db_defense = models.Defense(**defense.dict())
    db.add(db_defense)
    db.commit()
    db.refresh(db_defense)
    return db_defense


def update_defense(db: Session, defense_id: int, defense_update: schemas.DefenseUpdate):
    db_defense = get_defense(db, defense_id)
    if db_defense:
        update_data = defense_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_defense, key, value)
        db.commit()
        db.refresh(db_defense)
    return db_defense


def delete_defense(db: Session, defense_id: int):
    db_defense = get_defense(db, defense_id)
    if db_defense:
        db.delete(db_defense)
        db.commit()
    return db_defense


def get_defense_committee_member(db: Session, member_id: int):
    return db.query(models.DefenseCommitteeMember).filter(models.DefenseCommitteeMember.id == member_id).first()


def get_defense_committee_members(db: Session, defense_id: int):
    return db.query(models.DefenseCommitteeMember).filter(models.DefenseCommitteeMember.defense_id == defense_id).all()


def create_defense_committee_member(db: Session, member: schemas.DefenseCommitteeMemberCreate):
    db_member = models.DefenseCommitteeMember(**member.dict())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member


def delete_defense_committee_member(db: Session, member_id: int):
    db_member = get_defense_committee_member(db, member_id)
    if db_member:
        db.delete(db_member)
        db.commit()
    return db_member
