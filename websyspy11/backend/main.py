from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
import os

from config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    db_path = os.path.join(os.path.dirname(__file__), "database", "attendance.db")
    if not os.path.exists(db_path):
        from database.init_db import init_database
        init_database()
    yield

app = FastAPI(
    title=settings.APP_NAME,
    description="研究生考勤管理系统API接口文档",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    redirect_slashes=False
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

from routers import auth, users, meetings, attendance, leave, statistics

app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(users.router, prefix="/api/users", tags=["用户管理"])
app.include_router(meetings.router, prefix="/api/meetings", tags=["会议管理"])
app.include_router(attendance.router, prefix="/api/attendance", tags=["考勤管理"])
app.include_router(leave.router, prefix="/api/leave", tags=["请假管理"])
app.include_router(statistics.router, prefix="/api/statistics", tags=["统计报表"])

@app.get("/")
async def root():
    return {
        "message": "研究生考勤管理系统API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
