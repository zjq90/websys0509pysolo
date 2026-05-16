from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import users, disciplines, theses, statistics, students

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生管理系统",
    description="研究生管理系统API文档，包含学科管理、数据统计分析、学位论文评审管理等功能",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(disciplines.router)
app.include_router(theses.router)
app.include_router(statistics.router)
app.include_router(students.router)


@app.get("/")
def root():
    return {"message": "欢迎使用研究生管理系统API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
