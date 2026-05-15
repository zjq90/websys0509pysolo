from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, Boolean, Date
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    """用户表"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    real_name = Column(String(50))
    email = Column(String(100))
    phone = Column(String(20))
    role = Column(String(20), nullable=False)  # admin:管理员, student:学生, tutor:导师
    department_id = Column(Integer, ForeignKey("departments.id"))
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    is_active = Column(Boolean, default=True)
    
    department = relationship("Department", back_populates="users")
    student_profile = relationship("Student", back_populates="user", uselist=False)
    tutor_profile = relationship("Tutor", back_populates="user", uselist=False)

class Department(Base):
    """院系表"""
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    users = relationship("User", back_populates="department")
    majors = relationship("Major", back_populates="department")

class Major(Base):
    """专业表"""
    __tablename__ = "majors"
    
    id = Column(Integer, primary_key=True, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    degree_type = Column(String(20), nullable=False)  # master:硕士, doctor:博士
    description = Column(Text)
    enrollment_quota = Column(Integer)  # 招生名额
    created_at = Column(DateTime, default=datetime.now)
    
    department = relationship("Department", back_populates="majors")
    tutors = relationship("Tutor", back_populates="major")
    admission_plans = relationship("AdmissionPlan", back_populates="major")

class Tutor(Base):
    """导师表"""
    __tablename__ = "tutors"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    major_id = Column(Integer, ForeignKey("majors.id"))
    title = Column(String(50))  # 职称:教授、副教授等
    research_fields = Column(Text)  # 研究方向
    achievements = Column(Text)  # 学术成就
    contact_info = Column(Text)  # 联系方式
    avatar = Column(String(255))  # 头像
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("User", back_populates="tutor_profile")
    major = relationship("Major", back_populates="tutors")
    enrollments = relationship("Enrollment", back_populates="tutor")

class Student(Base):
    """学生表"""
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    id_card = Column(String(18))  # 身份证号
    student_number = Column(String(20))  # 学号
    gender = Column(String(10))
    birth_date = Column(Date)
    ethnicity = Column(String(20))  # 民族
    political_status = Column(String(20))  # 政治面貌
    undergraduate_school = Column(String(100))  # 本科学校
    undergraduate_major = Column(String(100))  # 本科专业
    address = Column(Text)
    avatar = Column(String(255))
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("User", back_populates="student_profile")
    applications = relationship("Application", back_populates="student")
    exam_scores = relationship("ExamScore", back_populates="student")
    enrollments = relationship("Enrollment", back_populates="student")

class AdmissionPlan(Base):
    """招生计划表"""
    __tablename__ = "admission_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer, nullable=False)  # 招生年份
    major_id = Column(Integer, ForeignKey("majors.id"), nullable=False)
    degree_type = Column(String(20), nullable=False)  # master, doctor
    admission_type = Column(String(20), nullable=False)  # unified:统考, recommend:推免
    plan_quota = Column(Integer, nullable=False)  # 计划名额
    exam_subjects = Column(Text)  # 考试科目
    requirements = Column(Text)  # 报考要求
    remarks = Column(Text)
    is_published = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    major = relationship("Major", back_populates="admission_plans")

class Application(Base):
    """报名表"""
    __tablename__ = "applications"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    admission_plan_id = Column(Integer, ForeignKey("admission_plans.id"), nullable=False)
    major_id = Column(Integer, ForeignKey("majors.id"), nullable=False)
    application_type = Column(String(20), nullable=False)  # unified:统考, recommend:推免
    degree_type = Column(String(20), nullable=False)  # master, doctor
    application_status = Column(String(20), default="pending")  # pending:待审核, approved:已通过, rejected:已拒绝
    application_time = Column(DateTime, default=datetime.now)
    review_time = Column(DateTime)
    reviewer_id = Column(Integer, ForeignKey("users.id"))
    review_comments = Column(Text)
    documents = Column(Text)  # 上传的材料文件
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="applications")

class ExamScore(Base):
    """考试成绩表"""
    __tablename__ = "exam_scores"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    application_id = Column(Integer, ForeignKey("applications.id"))
    exam_type = Column(String(20), nullable=False)  # preliminary:初试, retest:复试
    subject_name = Column(String(100), nullable=False)
    score = Column(Float, nullable=False)
    full_score = Column(Float, default=100)
    exam_date = Column(Date)
    is_published = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    
    student = relationship("Student", back_populates="exam_scores")

class Retest(Base):
    """复试安排表"""
    __tablename__ = "retests"
    
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"), nullable=False)
    retest_time = Column(DateTime, nullable=False)
    retest_location = Column(String(200))
    retest_content = Column(Text)
    interviewers = Column(String(200))
    retest_result = Column(String(20))  # pass:通过, fail:未通过
    retest_score = Column(Float)
    created_at = Column(DateTime, default=datetime.now)

class Recommendation(Base):
    """推免管理表"""
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    recommendation_type = Column(String(20), nullable=False)  # summer_camp:夏令营, internal:内推, external:外推
    application_id = Column(Integer, ForeignKey("applications.id"))
    university_from = Column(String(100))  # 来源学校
    university_to = Column(String(100))  # 目标学校
    status = Column(String(20), default="pending")  # pending, approved, rejected
    recommendation_letter = Column(Text)  # 推荐信
    created_at = Column(DateTime, default=datetime.now)

class Adjustment(Base):
    """调剂管理表"""
    __tablename__ = "adjustments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    original_application_id = Column(Integer, ForeignKey("applications.id"))
    target_major_id = Column(Integer, ForeignKey("majors.id"), nullable=False)
    adjustment_type = Column(String(20))  # pre_adjustment:预调剂, formal:正式调剂
    status = Column(String(20), default="pending")  # pending, approved, rejected
    apply_time = Column(DateTime, default=datetime.now)
    review_time = Column(DateTime)
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

class Enrollment(Base):
    """录取表"""
    __tablename__ = "enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    application_id = Column(Integer, ForeignKey("applications.id"))
    major_id = Column(Integer, ForeignKey("majors.id"), nullable=False)
    tutor_id = Column(Integer, ForeignKey("tutors.id"))
    degree_type = Column(String(20), nullable=False)
    enrollment_type = Column(String(20), nullable=False)  # unified, recommend, adjustment
    enrollment_status = Column(String(20), default="proposed")  # proposed:拟录取, confirmed:已确认, enrolled:已入学
    enrollment_date = Column(Date)
    student_number = Column(String(20))
    remarks = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    student = relationship("Student", back_populates="enrollments")
    tutor = relationship("Tutor", back_populates="enrollments")

class Notice(Base):
    """通知公告表"""
    __tablename__ = "notices"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    notice_type = Column(String(20))  # admission:招生通知, exam:考试通知, enrollment:录取通知, other:其他
    publisher_id = Column(Integer, ForeignKey("users.id"))
    publish_time = Column(DateTime, default=datetime.now)
    is_published = Column(Boolean, default=False)
    view_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now)

class FAQ(Base):
    """在线问答表"""
    __tablename__ = "faqs"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    question = Column(Text, nullable=False)
    answer = Column(Text)
    answerer_id = Column(Integer, ForeignKey("users.id"))
    question_time = Column(DateTime, default=datetime.now)
    answer_time = Column(DateTime)
    status = Column(String(20), default="pending")  # pending:待回答, answered:已回答
    is_public = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)

class ExamSubject(Base):
    """考试科目表（自命题）"""
    __tablename__ = "exam_subjects"
    
    id = Column(Integer, primary_key=True, index=True)
    subject_code = Column(String(20), unique=True, nullable=False)
    subject_name = Column(String(100), nullable=False)
    major_id = Column(Integer, ForeignKey("majors.id"))
    is_self_proposed = Column(Boolean, default=True)  # 是否自命题
    full_score = Column(Float, default=150)
    description = Column(Text)
    syllabus = Column(Text)  # 考试大纲
    reference_books = Column(Text)  # 参考书目
    created_at = Column(DateTime, default=datetime.now)
