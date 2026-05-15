from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from database import engine, Base
from routers import auth, department, student, training_program, personal_plan, course, grade, thesis, joint_training, evaluation

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生管理系统 API",
    description="研究生培养管理系统后端API接口",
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

app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(department.router, prefix="/api/departments", tags=["院系管理"])
app.include_router(student.router, prefix="/api/students", tags=["学生管理"])
app.include_router(training_program.router, prefix="/api/training-programs", tags=["培养方案"])
app.include_router(personal_plan.router, prefix="/api/personal-plans", tags=["个人培养计划"])
app.include_router(course.router, prefix="/api/courses", tags=["课程管理"])
app.include_router(grade.router, prefix="/api/grades", tags=["成绩管理"])
app.include_router(thesis.router, prefix="/api/theses", tags=["论文管理"])
app.include_router(joint_training.router, prefix="/api/joint-training", tags=["联合培养"])
app.include_router(evaluation.router, prefix="/api/evaluations", tags=["导师评价"])


@app.get("/")
def root():
    return {"message": "研究生管理系统 API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
