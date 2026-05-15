from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from . import models  # 导入所有模型以创建表
from .routers import auth, users, departments, supervisors, students, selection, defenses

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生管理系统 API",
    description="研究生管理系统后端API，包括导师管理、师生互选、答辩管理等功能",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(departments.router, prefix="/api")
app.include_router(supervisors.router, prefix="/api")
app.include_router(students.router, prefix="/api")
app.include_router(selection.router, prefix="/api")
app.include_router(defenses.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "欢迎使用研究生管理系统 API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
