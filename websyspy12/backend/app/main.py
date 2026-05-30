from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from .database import engine, Base
from .routers import auth, admin, advisor, student, common

Base.metadata.create_all(bind=engine)

app = FastAPI(title="博士后招录管理系统", description="博士后招录管理系统API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(advisor.router)
app.include_router(student.router)
app.include_router(common.router)


@app.get("/")
def root():
    return {"message": "博士后招录管理系统 API"}


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
