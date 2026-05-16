from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="部门名称")
    code = Column(String(50), unique=True, comment="部门编码")
    description = Column(Text, comment="部门描述")
    parent_id = Column(Integer, ForeignKey("departments.id"), comment="上级部门ID")
    sort_order = Column(Integer, default=0, comment="排序")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    parent = relationship("Department", remote_side=[id])
    users = relationship("User", back_populates="department")


class Role(Base):
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="角色名称")
    code = Column(String(50), unique=True, comment="角色编码")
    description = Column(Text, comment="角色描述")
    is_system = Column(Boolean, default=False, comment="是否系统角色")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    users = relationship("User", back_populates="role")
    role_permissions = relationship("RolePermission", back_populates="role")


class Permission(Base):
    __tablename__ = "permissions"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="权限名称")
    code = Column(String(100), unique=True, comment="权限编码")
    type = Column(String(50), comment="权限类型: menu/button/api")
    parent_id = Column(Integer, ForeignKey("permissions.id"), comment="父权限ID")
    path = Column(String(200), comment="路由路径")
    icon = Column(String(100), comment="图标")
    sort_order = Column(Integer, default=0, comment="排序")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    parent = relationship("Permission", remote_side=[id])
    role_permissions = relationship("RolePermission", back_populates="permission")


class RolePermission(Base):
    __tablename__ = "role_permissions"
    
    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    permission_id = Column(Integer, ForeignKey("permissions.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    role = relationship("Role", back_populates="role_permissions")
    permission = relationship("Permission", back_populates="role_permissions")


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    password = Column(String(255), nullable=False, comment="密码")
    real_name = Column(String(100), comment="真实姓名")
    email = Column(String(100), comment="邮箱")
    phone = Column(String(20), comment="电话")
    avatar = Column(String(255), comment="头像")
    role_id = Column(Integer, ForeignKey("roles.id"), comment="角色ID")
    department_id = Column(Integer, ForeignKey("departments.id"), comment="部门ID")
    user_type = Column(String(20), default="admin", comment="用户类型: admin/teacher/student")
    
    allow_login = Column(Boolean, default=True, comment="是否允许登录")
    allow_modify = Column(Boolean, default=True, comment="是否允许修改数据")
    is_active = Column(Boolean, default=True, comment="是否启用")
    last_login_at = Column(DateTime(timezone=True), comment="最后登录时间")
    last_login_ip = Column(String(50), comment="最后登录IP")
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    role = relationship("Role", back_populates="users")
    department = relationship("Department", back_populates="users")
    teacher = relationship("Teacher", back_populates="user", uselist=False)
    student = relationship("Student", back_populates="user", uselist=False)


class MenuConfig(Base):
    __tablename__ = "menu_configs"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="菜单名称")
    code = Column(String(100), unique=True, comment="菜单编码")
    path = Column(String(200), comment="路由路径")
    icon = Column(String(100), comment="图标")
    parent_id = Column(Integer, ForeignKey("menu_configs.id"), comment="父菜单ID")
    sort_order = Column(Integer, default=0, comment="排序")
    position = Column(String(50), default="sidebar", comment="菜单位置: sidebar/top/footer")
    is_visible = Column(Boolean, default=True, comment="是否可见")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    parent = relationship("MenuConfig", remote_side=[id])


class Semester(Base):
    __tablename__ = "semesters"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="学期名称")
    code = Column(String(50), unique=True, comment="学期编码")
    year = Column(Integer, nullable=False, comment="学年")
    semester_type = Column(String(20), comment="学期类型: 春季/秋季/夏季")
    start_date = Column(DateTime, comment="开始日期")
    end_date = Column(DateTime, comment="结束日期")
    is_current = Column(Boolean, default=False, comment="是否当前学期")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    courses = relationship("Course", back_populates="semester")


class Teacher(Base):
    __tablename__ = "teachers"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, comment="关联用户ID")
    teacher_no = Column(String(50), unique=True, nullable=False, comment="教师工号")
    name = Column(String(100), nullable=False, comment="教师姓名")
    gender = Column(String(10), comment="性别")
    title = Column(String(50), comment="职称")
    department = Column(String(100), comment="所属院系")
    email = Column(String(100), comment="邮箱")
    phone = Column(String(20), comment="电话")
    research_area = Column(String(200), comment="研究方向")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    user = relationship("User", back_populates="teacher")
    courses = relationship("Course", back_populates="teacher")


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, comment="关联用户ID")
    student_no = Column(String(50), unique=True, nullable=False, comment="学号")
    name = Column(String(100), nullable=False, comment="姓名")
    gender = Column(String(10), comment="性别")
    major = Column(String(100), comment="专业")
    grade = Column(String(20), comment="年级")
    department = Column(String(100), comment="所属院系")
    tutor_id = Column(Integer, ForeignKey("teachers.id"), comment="导师ID")
    email = Column(String(100), comment="邮箱")
    phone = Column(String(20), comment="电话")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    user = relationship("User", back_populates="student")
    tutor = relationship("Teacher")


class Classroom(Base):
    __tablename__ = "classrooms"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="教室名称")
    code = Column(String(50), unique=True, comment="教室编码")
    building = Column(String(100), comment="教学楼")
    capacity = Column(Integer, comment="容纳人数")
    equipment = Column(String(200), comment="设备说明")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(50), unique=True, nullable=False, comment="课程编码")
    course_name = Column(String(100), nullable=False, comment="课程名称")
    course_type = Column(String(50), comment="课程类型")
    credits = Column(Integer, comment="学分")
    hours = Column(Integer, comment="学时")
    semester_id = Column(Integer, ForeignKey("semesters.id"), comment="学期ID")
    teacher_id = Column(Integer, ForeignKey("teachers.id"), comment="授课教师ID")
    classroom_id = Column(Integer, ForeignKey("classrooms.id"), comment="上课教室ID")
    description = Column(Text, comment="课程描述")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    semester = relationship("Semester", back_populates="courses")
    teacher = relationship("Teacher", back_populates="courses")
    classroom = relationship("Classroom")


class SystemTemplate(Base):
    __tablename__ = "system_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="模板名称")
    code = Column(String(50), unique=True, comment="模板编码")
    type = Column(String(50), comment="模板类型")
    content = Column(Text, comment="模板内容")
    description = Column(Text, comment="模板描述")
    is_active = Column(Boolean, default=True, comment="是否启用")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
