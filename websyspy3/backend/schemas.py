from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from models import UserRole, ThesisStatus, GradeStatus


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


class UserBase(BaseModel):
    username: str = Field(..., max_length=50)
    real_name: str = Field(..., max_length=50)
    role: UserRole
    email: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime
    is_active: bool

    class Config:
        from_attributes = True


class DepartmentBase(BaseModel):
    code: str = Field(..., max_length=20)
    name: str = Field(..., max_length=100)
    description: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class TeacherBase(BaseModel):
    teacher_no: str = Field(..., max_length=20)
    department_id: int
    title: Optional[str] = Field(None, max_length=50)
    research_area: Optional[str] = Field(None, max_length=200)


class TeacherCreate(TeacherBase):
    user_id: int


class TeacherResponse(TeacherBase):
    id: int
    user: UserResponse

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_no: str = Field(..., max_length=20)
    department_id: int
    grade: str = Field(..., max_length=20)
    major: str = Field(..., max_length=100)
    research_direction: Optional[str] = Field(None, max_length=200)
    enrollment_date: Optional[date] = None
    expected_graduation_date: Optional[date] = None
    is_joint_training: bool = False
    joint_training_unit: Optional[str] = Field(None, max_length=200)


class StudentCreate(StudentBase):
    user_id: int
    supervisor_id: Optional[int] = None


class StudentUpdate(BaseModel):
    supervisor_id: Optional[int] = None
    research_direction: Optional[str] = None
    enrollment_date: Optional[date] = None
    expected_graduation_date: Optional[date] = None
    is_joint_training: Optional[bool] = None
    joint_training_unit: Optional[str] = None


class StudentResponse(StudentBase):
    id: int
    user: UserResponse
    supervisor: Optional[TeacherResponse] = None
    student_no: str

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    code: str = Field(..., max_length=20)
    name: str = Field(..., max_length=100)
    credits: float
    hours: Optional[int] = None
    course_type: str = Field(..., max_length=50)
    description: Optional[str] = None


class CourseCreate(CourseBase):
    pass


class CourseUpdate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class TrainingProgramBase(BaseModel):
    department_id: int
    name: str = Field(..., max_length=200)
    major: str = Field(..., max_length=100)
    grade: str = Field(..., max_length=20)
    total_credits_required: float
    description: Optional[str] = None


class TrainingProgramCreate(TrainingProgramBase):
    pass


class TrainingProgramUpdate(BaseModel):
    name: Optional[str] = None
    total_credits_required: Optional[float] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class TrainingProgramCourseCreate(BaseModel):
    course_id: int
    course_type: str
    is_required: bool = True


class TrainingProgramResponse(TrainingProgramBase):
    id: int
    created_at: datetime
    is_active: bool
    department: DepartmentResponse

    class Config:
        from_attributes = True


class PersonalPlanBase(BaseModel):
    student_id: int
    training_program_id: int


class PersonalPlanCreate(PersonalPlanBase):
    pass


class PersonalPlanCourseCreate(BaseModel):
    course_id: int
    semester: str
    is_elective: bool = False


class PersonalPlanUpdate(BaseModel):
    status: Optional[str] = None
    supervisor_comment: Optional[str] = None


class PersonalPlanResponse(BaseModel):
    id: int
    student_id: int
    training_program_id: int
    status: str
    submitted_at: Optional[datetime] = None
    approved_at: Optional[datetime] = None
    supervisor_comment: Optional[str] = None
    created_at: datetime
    student: StudentResponse
    training_program: TrainingProgramResponse

    class Config:
        from_attributes = True


class GradeBase(BaseModel):
    student_id: int
    course_id: int
    semester: str = Field(..., max_length=20)
    score: Optional[float] = None
    grade_level: Optional[str] = Field(None, max_length=20)


class GradeCreate(GradeBase):
    pass


class GradeUpdate(BaseModel):
    score: Optional[float] = None
    grade_level: Optional[str] = None
    status: Optional[GradeStatus] = None


class GradeResponse(GradeBase):
    id: int
    status: GradeStatus
    is_from_joint_unit: bool
    joint_unit_name: Optional[str] = None
    created_at: datetime
    course: CourseResponse
    student: StudentResponse

    class Config:
        from_attributes = True


class ThesisBase(BaseModel):
    student_id: int
    title: Optional[str] = Field(None, max_length=500)


class ThesisCreate(ThesisBase):
    pass


class ThesisProposalUpdate(BaseModel):
    proposal_title: str = Field(..., max_length=500)
    proposal_content: str


class ThesisMidtermUpdate(BaseModel):
    midterm_report_content: str


class ThesisReview(BaseModel):
    comment: str
    approved: bool


class ThesisResponse(BaseModel):
    id: int
    student_id: int
    title: Optional[str] = None
    status: ThesisStatus
    proposal_title: Optional[str] = None
    proposal_submitted_at: Optional[datetime] = None
    midterm_submitted_at: Optional[datetime] = None
    midterm_review_result: Optional[str] = None
    created_at: datetime
    student: StudentResponse

    class Config:
        from_attributes = True


class JointTrainingUnitBase(BaseModel):
    name: str = Field(..., max_length=200)
    code: str = Field(..., max_length=50)
    contact_person: Optional[str] = Field(None, max_length=50)
    contact_phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    api_endpoint: Optional[str] = Field(None, max_length=500)


class JointTrainingUnitCreate(JointTrainingUnitBase):
    pass


class JointTrainingUnitResponse(JointTrainingUnitBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class JointTrainingRecordBase(BaseModel):
    student_id: int
    unit_id: int
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class JointTrainingRecordCreate(JointTrainingRecordBase):
    pass


class JointTrainingRecord(JointTrainingRecordBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class JointTrainingGradeSync(BaseModel):
    student_no: str
    course_code: str
    course_name: str
    credits: float
    score: float
    semester: str
    unit_code: str


class EvaluationBase(BaseModel):
    teacher_id: int
    student_id: int
    semester: str = Field(..., max_length=20)
    content: str
    score: Optional[float] = None


class EvaluationCreate(EvaluationBase):
    pass


class EvaluationResponse(EvaluationBase):
    id: int
    created_at: datetime
    student: StudentResponse

    class Config:
        from_attributes = True


class PersonalPlanCourseResponse(BaseModel):
    id: int
    personal_plan_id: int
    course_id: int
    course: CourseResponse
    semester: str
    is_elective: bool

    class Config:
        from_attributes = True
