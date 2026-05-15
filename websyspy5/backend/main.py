from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from database.session import engine, init_db
from database.models import Base
from api import auth, students, theses, degree, achievements, colleges

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="研究生学位管理系统",
    description="研究生学位管理系统API文档",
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

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(auth.router, prefix="/api")
app.include_router(students.router, prefix="/api")
app.include_router(theses.router, prefix="/api")
app.include_router(degree.router, prefix="/api")
app.include_router(achievements.router, prefix="/api")
app.include_router(colleges.router, prefix="/api")


@app.get("/")
def root():
    return {
        "message": "研究生学位管理系统API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
