"""
博士后进出站管理系统 - ORM模型定义
包含所有数据库表结构定义
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, Date
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    """用户表 - 存储系统用户信息（博士后和管理员）"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True, comment="用户名/登录名")
    password_hash = Column(String(256), nullable=False, comment="密码哈希")
    real_name = Column(String(50), nullable=False, comment="真实姓名")
    role = Column(String(20), nullable=False, default="postdoc", comment="角色: admin/postdoc")
    phone = Column(String(20), comment="手机号")
    email = Column(String(100), comment="邮箱")
    avatar = Column(String(255), comment="头像路径")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    postdoc_profile = relationship("PostdocProfile", back_populates="user", uselist=False)
    applications = relationship("Application", back_populates="user")
    checkins = relationship("Checkin", back_populates="user")
    assessments = relationship("Assessment", back_populates="user")


class PostdocProfile(Base):
    """博士后基本资料表"""
    __tablename__ = "postdoc_profiles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False, comment="关联用户ID")
    employee_no = Column(String(50), comment="工号")
    department = Column(String(100), comment="科室")
    station_type = Column(String(20), comment="站点类型: workstation/mobile_station")
    gender = Column(String(10), comment="性别")
    birth_date = Column(Date, comment="出生日期")
    nationality = Column(String(50), comment="国籍")
    ethnicity = Column(String(50), comment="民族")
    political_status = Column(String(50), comment="政治面貌")
    id_card = Column(String(30), comment="身份证号")
    title_level = Column(String(50), comment="职称等级")
    discipline = Column(String(100), comment="学科")
    research_direction = Column(String(200), comment="研究方向")
    supervisor = Column(String(50), comment="导师姓名")
    co_supervisor = Column(String(50), comment="合作导师姓名")
    station_status = Column(String(20), default="not_entered", comment="在站状态: not_entered/in_station/out_station/withdrawn")
    entry_date = Column(Date, comment="进站日期")
    expected_exit_date = Column(Date, comment="预计出站日期")
    actual_exit_date = Column(Date, comment="实际出站日期")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    user = relationship("User", back_populates="postdoc_profile")
    study_abroad = relationship("StudyAbroad", back_populates="profile", cascade="all, delete-orphan")
    education = relationship("Education", back_populates="profile", cascade="all, delete-orphan")
    work_experience = relationship("WorkExperience", back_populates="profile", cascade="all, delete-orphan")
    research_projects = relationship("ResearchProject", back_populates="profile", cascade="all, delete-orphan")


class StudyAbroad(Base):
    """留学经历表"""
    __tablename__ = "study_abroad"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    profile_id = Column(Integer, ForeignKey("postdoc_profiles.id"), nullable=False, comment="关联基本资料ID")
    country = Column(String(100), comment="国家")
    university = Column(String(200), comment="学校")
    start_date = Column(Date, comment="开始日期")
    end_date = Column(Date, comment="结束日期")
    research_topic = Column(String(300), comment="研究课题")
    description = Column(Text, comment="描述")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    profile = relationship("PostdocProfile", back_populates="study_abroad")


class Education(Base):
    """学习经历表"""
    __tablename__ = "education"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    profile_id = Column(Integer, ForeignKey("postdoc_profiles.id"), nullable=False, comment="关联基本资料ID")
    school = Column(String(200), comment="学校")
    major = Column(String(200), comment="专业")
    degree = Column(String(50), comment="学位: bachelor/master/doctor/postdoc")
    start_date = Column(Date, comment="开始日期")
    end_date = Column(Date, comment="结束日期")
    description = Column(Text, comment="描述")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    profile = relationship("PostdocProfile", back_populates="education")


class WorkExperience(Base):
    """工作经历表"""
    __tablename__ = "work_experience"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    profile_id = Column(Integer, ForeignKey("postdoc_profiles.id"), nullable=False, comment="关联基本资料ID")
    company = Column(String(200), comment="单位名称")
    position = Column(String(100), comment="职位")
    start_date = Column(Date, comment="开始日期")
    end_date = Column(Date, comment="结束日期")
    description = Column(Text, comment="描述")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    profile = relationship("PostdocProfile", back_populates="work_experience")


class ResearchProject(Base):
    """科研项目表"""
    __tablename__ = "research_projects"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    profile_id = Column(Integer, ForeignKey("postdoc_profiles.id"), nullable=False, comment="关联基本资料ID")
    project_name = Column(String(300), comment="项目名称")
    project_type = Column(String(50), comment="项目类型: national/provincial/municipal/enterprise/other")
    project_level = Column(String(50), comment="项目级别")
    role = Column(String(100), comment="在项目中角色")
    funding = Column(Float, comment="经费(万元)")
    start_date = Column(Date, comment="开始日期")
    end_date = Column(Date, comment="结束日期")
    status = Column(String(20), default="ongoing", comment="项目状态: ongoing/completed")
    description = Column(Text, comment="描述")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    profile = relationship("PostdocProfile", back_populates="research_projects")


class Application(Base):
    """进出站申请表"""
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, comment="申请人用户ID")
    application_type = Column(String(20), nullable=False, comment="申请类型: entry/early_exit/extension_exit/withdraw")
    status = Column(String(20), default="pending", comment="审批状态: pending/approved/rejected/returned")
    employee_no = Column(String(50), comment="工号")
    department = Column(String(100), comment="科室")
    station_type = Column(String(20), comment="站点类型")
    application_date = Column(Date, comment="申请日期")
    entry_date = Column(Date, comment="进站日期(进站申请时填写)")
    expected_exit_date = Column(Date, comment="预计出站日期")
    extension_months = Column(Integer, comment="延期月数(延期出站时填写)")
    reason = Column(Text, comment="申请理由")
    remark = Column(Text, comment="备注")
    review_comment = Column(Text, comment="审批意见")
    reviewer_id = Column(Integer, comment="审批人ID")
    review_time = Column(DateTime, comment="审批时间")
    materials = Column(Text, comment="申请材料路径(JSON数组)")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    user = relationship("User", back_populates="applications")


class Checkin(Base):
    """报到记录表"""
    __tablename__ = "checkins"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, comment="博士后用户ID")
    employee_no = Column(String(50), comment="工号")
    real_name = Column(String(50), comment="姓名")
    department = Column(String(100), comment="科室")
    checkin_time = Column(DateTime, comment="报到时间")
    checkin_method = Column(String(20), default="manual", comment="报到方式: qrcode/manual")
    status = Column(String(20), default="checked_in", comment="报到状态: checked_in/cancelled")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")

    user = relationship("User", back_populates="checkins")


class CheckinNotice(Base):
    """报到须知表"""
    __tablename__ = "checkin_notices"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False, comment="须知标题")
    content = Column(Text, nullable=False, comment="须知内容")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")


class AssessmentSetting(Base):
    """考核设置表 - 预设开题/中期/出站考核时间"""
    __tablename__ = "assessment_settings"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    assessment_type = Column(String(30), nullable=False, comment="考核类型: opening/midterm/exit")
    department = Column(String(100), comment="适用科室(空表示全部)")
    preset_date = Column(Date, comment="预设开始日期")
    duration_days = Column(Integer, default=30, comment="持续天数")
    reminder_days_before = Column(Integer, default=7, comment="提前几天提醒")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")


class Assessment(Base):
    """考核记录表 - 博士后提交的考核资料"""
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, comment="博士后用户ID")
    assessment_type = Column(String(30), nullable=False, comment="考核类型: opening/midterm/exit")
    title = Column(String(300), comment="考核题目/报告标题")
    content = Column(Text, comment="考核内容摘要")
    submit_date = Column(Date, comment="提交日期")
    status = Column(String(20), default="submitted", comment="状态: submitted/under_review/passed/failed")
    score = Column(Float, comment="评分")
    comment = Column(Text, comment="评审意见")
    materials = Column(Text, comment="考核材料路径(JSON数组)")
    reviewer_id = Column(Integer, comment="评审人ID")
    review_time = Column(DateTime, comment="评审时间")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")

    user = relationship("User", back_populates="assessments")


class ExitRequirement(Base):
    """出站条件设置表"""
    __tablename__ = "exit_requirements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(200), nullable=False, comment="条件名称")
    description = Column(Text, comment="条件描述")
    requirement_type = Column(String(50), comment="条件类型: paper/project/patent/assessment/other")
    min_count = Column(Integer, default=1, comment="最少需要完成数量")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")


class ExitRequirementRecord(Base):
    """出站条件达成记录表"""
    __tablename__ = "exit_requirement_records"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, comment="博士后用户ID")
    requirement_id = Column(Integer, ForeignKey("exit_requirements.id"), nullable=False, comment="出站条件ID")
    completed_count = Column(Integer, default=0, comment="已完成数量")
    evidence = Column(Text, comment="证明材料路径(JSON数组)")
    is_qualified = Column(Boolean, default=False, comment="是否达标")
    remark = Column(Text, comment="备注")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
