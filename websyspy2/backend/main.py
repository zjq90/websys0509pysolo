from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.database import engine, Base
from routers import auth, students, payments, profile

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生学籍管理系统",
    description="基于FastAPI的研究生学籍管理系统后端API",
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
app.include_router(payments.router)
app.include_router(profile.router)

@app.get("/")
def root():
    return {"message": "研究生学籍管理系统API服务运行中", "docs": "/docs"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
