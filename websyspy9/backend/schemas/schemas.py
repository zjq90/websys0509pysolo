from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenPayload(BaseModel):
    sub: Optional[int] = None


class UserBase(BaseModel):
    username: str = Field(..., description="用户名")
    real_name: Optional[str] = Field(None, description="真实姓名")
    email: Optional[str] = Field(None, description="邮箱")
    phone: Optional[str] = Field(None, description="电话")
    role_id: Optional[int] = Field(None, description="角色ID")
    department_id: Optional[int] = Field(None, description="部门ID")
    user_type: Optional[str] = Field("admin", description="用户类型")
    allow_login: Optional[bool] = Field(True, description="是否允许登录")
    allow_modify: Optional[bool] = Field(True, description="是否允许修改数据")
    is_active: Optional[bool] = Field(True, description="是否启用")


class UserCreate(UserBase):
    password: str = Field(..., description="密码")


class UserUpdate(UserBase):
    password: Optional[str] = Field(None, description="密码")


class User(UserBase):
    id: int
    last_login_at: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class RoleBase(BaseModel):
    name: str = Field(..., description="角色名称")
    code: str = Field(..., description="角色编码")
    description: Optional[str] = Field(None, description="角色描述")
    is_system: Optional[bool] = Field(False, description="是否系统角色")
    is_active: Optional[bool] = Field(True, description="是否启用")


class RoleCreate(RoleBase):
    pass


class RoleUpdate(RoleBase):
    pass


class Role(RoleBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PermissionBase(BaseModel):
    name: str = Field(..., description="权限名称")
    code: str = Field(..., description="权限编码")
    type: Optional[str] = Field(None, description="权限类型")
    parent_id: Optional[int] = Field(None, description="父权限ID")
    path: Optional[str] = Field(None, description="路由路径")
    icon: Optional[str] = Field(None, description="图标")
    sort_order: Optional[int] = Field(0, description="排序")
    is_active: Optional[bool] = Field(True, description="是否启用")


class PermissionCreate(PermissionBase):
    pass


class PermissionUpdate(PermissionBase):
    pass


class Permission(PermissionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class DepartmentBase(BaseModel):
    name: str = Field(..., description="部门名称")
    code: str = Field(..., description="部门编码")
    description: Optional[str] = Field(None, description="部门描述")
    parent_id: Optional[int] = Field(None, description="上级部门ID")
    sort_order: Optional[int] = Field(0, description="排序")
    is_active: Optional[bool] = Field(True, description="是否启用")


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(DepartmentBase):
    pass


class Department(DepartmentBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class MenuConfigBase(BaseModel):
    name: str = Field(..., description="菜单名称")
    code: str = Field(..., description="菜单编码")
    path: Optional[str] = Field(None, description="路由路径")
    icon: Optional[str] = Field(None, description="图标")
    parent_id: Optional[int] = Field(None, description="父菜单ID")
    sort_order: Optional[int] = Field(0, description="排序")
    position: Optional[str] = Field("sidebar", description="菜单位置")
    is_visible: Optional[bool] = Field(True, description="是否可见")
    is_active: Optional[bool] = Field(True, description="是否启用")


class MenuConfigCreate(MenuConfigBase):
    pass


class MenuConfigUpdate(MenuConfigBase):
    pass


class MenuConfig(MenuConfigBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class SemesterBase(BaseModel):
    name: str = Field(..., description="学期名称")
    code: str = Field(..., description="学期编码")
    year: int = Field(..., description="学年")
    semester_type: Optional[str] = Field(None, description="学期类型")
    start_date: Optional[datetime] = Field(None, description="开始日期")
    end_date: Optional[datetime] = Field(None, description="结束日期")
    is_current: Optional[bool] = Field(False, description="是否当前学期")
    is_active: Optional[bool] = Field(True, description="是否启用")


class SemesterCreate(SemesterBase):
    pass


class SemesterUpdate(SemesterBase):
    pass


class Semester(SemesterBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TeacherBase(BaseModel):
    teacher_no: str = Field(..., description="教师工号")
    name: str = Field(..., description="教师姓名")
    gender: Optional[str] = Field(None, description="性别")
    title: Optional[str] = Field(None, description="职称")
    department: Optional[str] = Field(None, description="所属院系")
    email: Optional[str] = Field(None, description="邮箱")
    phone: Optional[str] = Field(None, description="电话")
    research_area: Optional[str] = Field(None, description="研究方向")
    user_id: Optional[int] = Field(None, description="关联用户ID")
    is_active: Optional[bool] = Field(True, description="是否启用")


class TeacherCreate(TeacherBase):
    pass


class TeacherUpdate(TeacherBase):
    pass


class Teacher(TeacherBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    student_no: str = Field(..., description="学号")
    name: str = Field(..., description="姓名")
    gender: Optional[str] = Field(None, description="性别")
    major: Optional[str] = Field(None, description="专业")
    grade: Optional[str] = Field(None, description="年级")
    department: Optional[str] = Field(None, description="所属院系")
    tutor_id: Optional[int] = Field(None, description="导师ID")
    email: Optional[str] = Field(None, description="邮箱")
    phone: Optional[str] = Field(None, description="电话")
    user_id: Optional[int] = Field(None, description="关联用户ID")
    is_active: Optional[bool] = Field(True, description="是否启用")


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class Student(StudentBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ClassroomBase(BaseModel):
    name: str = Field(..., description="教室名称")
    code: str = Field(..., description="教室编码")
    building: Optional[str] = Field(None, description="教学楼")
    capacity: Optional[int] = Field(None, description="容纳人数")
    equipment: Optional[str] = Field(None, description="设备说明")
    is_active: Optional[bool] = Field(True, description="是否启用")


class ClassroomCreate(ClassroomBase):
    pass


class ClassroomUpdate(ClassroomBase):
    pass


class Classroom(ClassroomBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    course_code: str = Field(..., description="课程编码")
    course_name: str = Field(..., description="课程名称")
    course_type: Optional[str] = Field(None, description="课程类型")
    credits: Optional[int] = Field(None, description="学分")
    hours: Optional[int] = Field(None, description="学时")
    semester_id: Optional[int] = Field(None, description="学期ID")
    teacher_id: Optional[int] = Field(None, description="授课教师ID")
    classroom_id: Optional[int] = Field(None, description="上课教室ID")
    description: Optional[str] = Field(None, description="课程描述")
    is_active: Optional[bool] = Field(True, description="是否启用")


class CourseCreate(CourseBase):
    pass


class CourseUpdate(CourseBase):
    pass


class Course(CourseBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class SystemTemplateBase(BaseModel):
    name: str = Field(..., description="模板名称")
    code: str = Field(..., description="模板编码")
    type: Optional[str] = Field(None, description="模板类型")
    content: Optional[str] = Field(None, description="模板内容")
    description: Optional[str] = Field(None, description="模板描述")
    is_active: Optional[bool] = Field(True, description="是否启用")


class SystemTemplateCreate(SystemTemplateBase):
    pass


class SystemTemplateUpdate(SystemTemplateBase):
    pass


class SystemTemplate(SystemTemplateBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class RolePermissionCreate(BaseModel):
    role_id: int
    permission_ids: List[int]


class PasswordQuery(BaseModel):
    user_id: int


class UserLogin(BaseModel):
    username: str
    password: str
