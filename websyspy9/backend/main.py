from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime

from config.settings import settings
from config.database import get_db, engine
from models.models import Base, User, Role, Permission, RolePermission
from utils.security import get_password_hash

from api.auth import router as auth
from api.users import router as users
from api.roles import router as roles
from api.permissions import router as permissions
from api.departments import router as departments
from api.menus import router as menus
from api.semesters import router as semesters
from api.teachers import router as teachers
from api.students import router as students
from api.classrooms import router as classrooms
from api.courses import router as courses
from api.templates import router as templates

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生后台管理系统",
    description="基于FastAPI的研究生管理系统",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth, prefix=f"{settings.API_V1_STR}/auth", tags=["认证"])
app.include_router(users, prefix=settings.API_V1_STR, tags=["用户管理"])
app.include_router(roles, prefix=settings.API_V1_STR, tags=["角色管理"])
app.include_router(permissions, prefix=settings.API_V1_STR, tags=["权限管理"])
app.include_router(departments, prefix=settings.API_V1_STR, tags=["部门管理"])
app.include_router(menus, prefix=settings.API_V1_STR, tags=["菜单管理"])
app.include_router(semesters, prefix=settings.API_V1_STR, tags=["学期管理"])
app.include_router(teachers, prefix=settings.API_V1_STR, tags=["教师管理"])
app.include_router(students, prefix=settings.API_V1_STR, tags=["学生管理"])
app.include_router(classrooms, prefix=settings.API_V1_STR, tags=["教室管理"])
app.include_router(courses, prefix=settings.API_V1_STR, tags=["课程管理"])
app.include_router(templates, prefix=settings.API_V1_STR, tags=["系统模板"])


@app.on_event("startup")
def startup_event():
    db = next(get_db())
    
    permissions_data = [
        {"name": "用户管理", "code": "user:manage", "type": "menu", "path": "/users", "icon": "User", "sort_order": 1},
        {"name": "角色管理", "code": "role:manage", "type": "menu", "path": "/roles", "icon": "Lock", "sort_order": 2},
        {"name": "权限管理", "code": "perm:manage", "type": "menu", "path": "/permissions", "icon": "Key", "sort_order": 3},
        {"name": "部门管理", "code": "dept:manage", "type": "menu", "path": "/departments", "icon": "OfficeBuilding", "sort_order": 4},
        {"name": "菜单管理", "code": "menu:manage", "type": "menu", "path": "/menus", "icon": "Menu", "sort_order": 5},
        {"name": "学期管理", "code": "semester:manage", "type": "menu", "path": "/semesters", "icon": "Calendar", "sort_order": 6},
        {"name": "教师管理", "code": "teacher:manage", "type": "menu", "path": "/teachers", "icon": "Reading", "sort_order": 7},
        {"name": "学生管理", "code": "student:manage", "type": "menu", "path": "/students", "icon": "School", "sort_order": 8},
        {"name": "教室管理", "code": "classroom:manage", "type": "menu", "path": "/classrooms", "icon": "Home", "sort_order": 9},
        {"name": "课程管理", "code": "course:manage", "type": "menu", "path": "/courses", "icon": "Document", "sort_order": 10},
        {"name": "系统模板", "code": "template:manage", "type": "menu", "path": "/templates", "icon": "Files", "sort_order": 11},
    ]
    
    perm_objects = []
    for perm_data in permissions_data:
        perm = db.query(Permission).filter(Permission.code == perm_data["code"]).first()
        if not perm:
            perm = Permission(**perm_data)
            db.add(perm)
            db.flush()
        perm_objects.append(perm)
    db.commit()
    
    admin_role = db.query(Role).filter(Role.code == "admin").first()
    if not admin_role:
        admin_role = Role(
            name="超级管理员",
            code="admin",
            description="系统超级管理员，拥有所有权限",
            is_system=True
        )
        db.add(admin_role)
        db.commit()
        db.refresh(admin_role)
        
        for perm in perm_objects:
            rp = RolePermission(role_id=admin_role.id, permission_id=perm.id)
            db.add(rp)
        db.commit()
    
    admin_user = db.query(User).filter(User.username == "admin").first()
    if not admin_user:
        admin_user = User(
            username="admin",
            password=get_password_hash("admin123"),
            real_name="系统管理员",
            role_id=admin_role.id,
            user_type="admin",
            is_active=True
        )
        db.add(admin_user)
        db.commit()


@app.get("/")
def root():
    return {
        "message": "研究生后台管理系统",
        "version": "1.0.0",
        "docs": "/docs"
    }
