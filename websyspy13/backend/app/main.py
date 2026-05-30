"""
博士后进出站管理系统 - FastAPI主应用入口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.database import engine, Base
from app.routers import (
    auth_router, profile_router, application_router,
    checkin_router, assessment_router, statistics_router,
    exit_requirement_router, upload_router
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="博士后进出站管理系统",
    description="支持博士后信息填报、进出站申请审批、报到管理、考核管理、统计分析、出站条件判断等功能",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

upload_dir = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(upload_dir, exist_ok=True)

app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(application_router)
app.include_router(checkin_router)
app.include_router(assessment_router)
app.include_router(statistics_router)
app.include_router(exit_requirement_router)
app.include_router(upload_router)


@app.get("/", tags=["系统"])
def root():
    """系统根路径，返回基本信息"""
    return {
        "system": "博士后进出站管理系统",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/api/health", tags=["系统"])
def health_check():
    """健康检查接口"""
    return {"status": "ok", "message": "系统运行正常"}
