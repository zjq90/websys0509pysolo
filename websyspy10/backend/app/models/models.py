
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey, JSON, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="院系名称")
    code = Column(String(50), unique=True, nullable=False, comment="院系编号")
    description = Column(Text, comment="描述")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    users = relationship("User", back_populates="department")
    students = relationship("Student", back_populates="department")

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    password_hash = Column(String(255), nullable=False, comment="密码哈希")
    real_name = Column(String(50), nullable=False, comment="真实姓名")
    employee_id = Column(String(50), comment="工号/学号")
    department_id = Column(Integer, ForeignKey("departments.id"), comment="所属院系ID")
    role = Column(String(20), nullable=False, comment="角色: admin/teacher/student")
    phone = Column(String(20), comment="联系电话")
    email = Column(String(100), comment="邮箱")
    is_active = Column(Boolean, default=True, comment="是否激活")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    department = relationship("Department", back_populates="users")
    operation_logs = relationship("OperationLog", back_populates="operator")

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String(50), unique=True, nullable=False, comment="学号")
    name = Column(String(50), nullable=False, comment="姓名")
    gender = Column(String(10), comment="性别")
    birthday = Column(DateTime, comment="出生日期")
    id_card = Column(String(18), comment="身份证号")
    department_id = Column(Integer, ForeignKey("departments.id"), comment="院系ID")
    major = Column(String(100), comment="专业")
    student_type = Column(String(50), comment="学生类别: 硕士/博士/同等学力")
    enrollment_date = Column(DateTime, comment="入学日期")
    graduation_date = Column(DateTime, comment="毕业日期")
    degree = Column(String(50), comment="学位")
    education_level = Column(String(50), comment="学历")
    status = Column(String(20), default="在读", comment="状态: 在读/休学/退学/毕业")
    tutor = Column(String(50), comment="导师")
    phone = Column(String(20), comment="联系电话")
    email = Column(String(100), comment="邮箱")
    address = Column(String(255), comment="联系地址")
    political_status = Column(String(20), comment="政治面貌")
    nationality = Column(String(20), default="中国", comment="国籍")
    native_place = Column(String(100), comment="籍贯")
    marital_status = Column(String(10), comment="婚姻状况")
    company = Column(String(100), comment="工作单位")
    info_completed = Column(Boolean, default=False, comment="信息是否完善")
    extra_fields = Column(JSON, default=dict, comment="扩展字段")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    department = relationship("Department", back_populates="students")

class OperationLog(Base):
    __tablename__ = "operation_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    operator_id = Column(Integer, ForeignKey("users.id"), comment="操作人ID")
    operator_name = Column(String(50), comment="操作人姓名")
    operator_employee_id = Column(String(50), comment="操作人编号")
    operator_department = Column(String(100), comment="操作人院系")
    operation_type = Column(String(50), nullable=False, comment="操作类别: 新增/修改/删除/查询/导入/导出/登录")
    operation_keyword = Column(String(200), comment="操作关键字")
    operation_detail = Column(Text, comment="操作详情")
    ip_address = Column(String(50), comment="登录IP地址")
    login_location = Column(String(100), comment="登录地点")
    operation_time = Column(DateTime(timezone=True), server_default=func.now(), comment="操作时间")
    
    operator = relationship("User", back_populates="operation_logs")

class ReportTemplate(Base):
    __tablename__ = "report_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="模板名称")
    code = Column(String(50), unique=True, nullable=False, comment="模板编号")
    report_type = Column(String(50), comment="报表类型: 学籍/学历/成绩/高基报表")
    description = Column(Text, comment="模板描述")
    template_config = Column(JSON, nullable=False, comment="模板配置JSON")
    is_default = Column(Boolean, default=False, comment="是否默认模板")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_by = Column(Integer, comment="创建人ID")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class SystemConfig(Base):
    __tablename__ = "system_configs"
    
    id = Column(Integer, primary_key=True, index=True)
    config_key = Column(String(100), unique=True, nullable=False, comment="配置键")
    config_value = Column(Text, comment="配置值")
    config_type = Column(String(20), default="string", comment="配置类型: string/json/boolean/number")
    description = Column(Text, comment="配置描述")
    category = Column(String(50), comment="配置分类")
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class DataImportExportRecord(Base):
    __tablename__ = "data_import_export_records"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(10), nullable=False, comment="类型: import/export")
    data_type = Column(String(50), nullable=False, comment="数据类型: 学籍/学历/成绩")
    file_name = Column(String(255), nullable=False, comment="文件名")
    file_size = Column(Float, comment="文件大小(KB)")
    total_count = Column(Integer, comment="数据总数")
    success_count = Column(Integer, comment="成功数")
    fail_count = Column(Integer, comment="失败数")
    status = Column(String(20), default="processing", comment="状态: processing/completed/failed")
    error_message = Column(Text, comment="错误信息")
    operator_id = Column(Integer, comment="操作人ID")
    operator_name = Column(String(50), comment="操作人姓名")
    start_time = Column(DateTime(timezone=True), server_default=func.now())
    end_time = Column(DateTime(timezone=True), comment="结束时间")
    file_path = Column(String(500), comment="文件路径")

class StudentLoginConfig(Base):
    __tablename__ = "student_login_configs"
    
    id = Column(Integer, primary_key=True, index=True)
    student_type = Column(String(50), unique=True, nullable=False, comment="学生类别")
    start_time = Column(DateTime(timezone=True), nullable=False, comment="开放开始时间")
    end_time = Column(DateTime(timezone=True), nullable=False, comment="开放结束时间")
    enabled_features = Column(JSON, default=list, comment="开放功能列表")
    is_enabled = Column(Boolean, default=True, comment="是否启用")
    description = Column(Text, comment="说明")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
