from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, students, warning, progress

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生管理系统 API",
    description="研究生学业预警管理系统后端API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(students.router)
app.include_router(warning.router)
app.include_router(progress.router)


@app.get("/")
async def root():
    return {"message": "Graduate Management System API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
