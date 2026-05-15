from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, date


class UserBase(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: str
    real_name: str


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    real_name: Optional[str] = None
    status: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(UserBase):
    id: int
    avatar: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


class DepartmentBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class SupervisorBase(BaseModel):
    employee_id: str
    title: Optional[str] = None
    research_direction: Optional[str] = None
    education_background: Optional[str] = None
    work_experience: Optional[str] = None
    achievements: Optional[str] = None
    max_students: Optional[int] = 5
    is_selected: Optional[bool] = True
    is_showcase: Optional[bool] = False


class SupervisorCreate(SupervisorBase):
    user_id: int
    department_id: int


class SupervisorUpdate(BaseModel):
    title: Optional[str] = None
    research_direction: Optional[str] = None
    education_background: Optional[str] = None
    work_experience: Optional[str] = None
    achievements: Optional[str] = None
    max_students: Optional[int] = None
    is_selected: Optional[bool] = None
    is_showcase: Optional[bool] = None
    selection_status: Optional[str] = None


class SupervisorResponse(SupervisorBase):
    id: int
    user_id: int
    department_id: int
    current_students: int
    selection_status: str
    user: UserResponse
    department: DepartmentResponse

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_id: str
    grade: Optional[str] = None
    major: Optional[str] = None
    research_interest: Optional[str] = None
    enrollment_date: Optional[date] = None
    is_selected: Optional[bool] = True


class StudentCreate(StudentBase):
    user_id: int
    department_id: int


class StudentUpdate(BaseModel):
    grade: Optional[str] = None
    major: Optional[str] = None
    research_interest: Optional[str] = None
    enrollment_date: Optional[date] = None
    is_selected: Optional[bool] = None
    selection_status: Optional[str] = None


class StudentResponse(StudentBase):
    id: int
    user_id: int
    department_id: int
    selection_status: str
    user: UserResponse
    department: DepartmentResponse

    class Config:
        from_attributes = True


class SelectionScheduleBase(BaseModel):
    name: str
    academic_year: str
    start_time: datetime
    end_time: datetime
    description: Optional[str] = None


class SelectionScheduleCreate(SelectionScheduleBase):
    pass


class SelectionScheduleUpdate(BaseModel):
    name: Optional[str] = None
    academic_year: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    description: Optional[str] = None
    status: Optional[str] = None


class SelectionScheduleResponse(SelectionScheduleBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class SelectionBase(BaseModel):
    schedule_id: int
    student_id: int
    supervisor_id: int
    priority: Optional[int] = 1


class SelectionCreate(SelectionBase):
    pass


class SelectionUpdate(BaseModel):
    student_status: Optional[str] = None
    supervisor_status: Optional[str] = None
    department_status: Optional[str] = None
    graduate_school_status: Optional[str] = None
    final_status: Optional[str] = None


class SelectionResponse(SelectionBase):
    id: int
    student_status: str
    supervisor_status: str
    department_status: str
    graduate_school_status: str
    final_status: str
    created_at: datetime
    updated_at: Optional[datetime]
    student: StudentResponse
    supervisor: SupervisorResponse

    class Config:
        from_attributes = True


class SupervisionBase(BaseModel):
    student_id: int
    supervisor_id: int
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    supervision_type: Optional[str] = None


class SupervisionCreate(SupervisionBase):
    pass


class SupervisionUpdate(BaseModel):
    end_date: Optional[date] = None
    status: Optional[str] = None
    supervision_type: Optional[str] = None


class SupervisionResponse(SupervisionBase):
    id: int
    status: str
    created_at: datetime
    student: StudentResponse
    supervisor: SupervisorResponse

    class Config:
        from_attributes = True


class SupervisorEvaluationBase(BaseModel):
    supervisor_id: int
    evaluation_year: str
    teaching_score: Optional[float] = None
    research_score: Optional[float] = None
    ethics_score: Optional[float] = None
    overall_score: Optional[float] = None
    comments: Optional[str] = None


class SupervisorEvaluationCreate(SupervisorEvaluationBase):
    evaluator_id: int


class SupervisorEvaluationUpdate(BaseModel):
    teaching_score: Optional[float] = None
    research_score: Optional[float] = None
    ethics_score: Optional[float] = None
    overall_score: Optional[float] = None
    comments: Optional[str] = None
    status: Optional[str] = None


class SupervisorEvaluationResponse(SupervisorEvaluationBase):
    id: int
    evaluator_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class SupervisorTrainingBase(BaseModel):
    supervisor_id: int
    training_name: str
    training_date: Optional[date] = None
    training_content: Optional[str] = None
    training_hours: Optional[float] = None
    certificate: Optional[str] = None


class SupervisorTrainingCreate(SupervisorTrainingBase):
    pass


class SupervisorTrainingUpdate(BaseModel):
    training_name: Optional[str] = None
    training_date: Optional[date] = None
    training_content: Optional[str] = None
    training_hours: Optional[float] = None
    certificate: Optional[str] = None
    status: Optional[str] = None


class SupervisorTrainingResponse(SupervisorTrainingBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class DefenseCommitteeMemberBase(BaseModel):
    name: str
    title: Optional[str] = None
    affiliation: Optional[str] = None
    is_chair: Optional[bool] = False
    role: Optional[str] = None


class DefenseCommitteeMemberCreate(DefenseCommitteeMemberBase):
    defense_id: int


class DefenseCommitteeMemberResponse(DefenseCommitteeMemberBase):
    id: int

    class Config:
        from_attributes = True


class DefenseBase(BaseModel):
    student_id: int
    defense_type: str
    thesis_title: str
    thesis_abstract: Optional[str] = None
    thesis_file: Optional[str] = None
    application_date: Optional[date] = None
    defense_date: Optional[date] = None
    defense_location: Optional[str] = None
    supervisor_opinion: Optional[str] = None


class DefenseCreate(DefenseBase):
    pass


class DefenseUpdate(BaseModel):
    thesis_title: Optional[str] = None
    thesis_abstract: Optional[str] = None
    thesis_file: Optional[str] = None
    defense_date: Optional[date] = None
    defense_location: Optional[str] = None
    supervisor_opinion: Optional[str] = None
    supervisor_status: Optional[str] = None
    department_status: Optional[str] = None
    graduate_school_status: Optional[str] = None
    defense_result: Optional[str] = None
    defense_score: Optional[float] = None
    committee_opinion: Optional[str] = None
    degree_awarded: Optional[bool] = None
    status: Optional[str] = None


class DefenseResponse(DefenseBase):
    id: int
    supervisor_status: str
    department_status: str
    graduate_school_status: str
    defense_result: Optional[str]
    defense_score: Optional[float]
    committee_opinion: Optional[str]
    degree_awarded: bool
    status: str
    created_at: datetime
    updated_at: Optional[datetime]
    student: StudentResponse
    committee_members: List[DefenseCommitteeMemberResponse]

    class Config:
        from_attributes = True
