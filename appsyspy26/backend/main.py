from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from backend.config import settings
from backend.database import Base, engine
from backend.routers import (
    property, tenant, contract, bill,
    reminder, utility, maintenance
)


def create_tables():
    Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="专为个人房东（包租婆/二房东）设计的轻量化收租系统API",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_prefix = settings.API_V1_PREFIX

app.include_router(property.router, prefix=api_prefix)
app.include_router(tenant.router, prefix=api_prefix)
app.include_router(contract.router, prefix=api_prefix)
app.include_router(bill.router, prefix=api_prefix)
app.include_router(reminder.router, prefix=api_prefix)
app.include_router(utility.router, prefix=api_prefix)
app.include_router(maintenance.router, prefix=api_prefix)


@app.get("/", summary="API根路径")
async def root():
    return {
        "message": "欢迎使用个人房东收租系统API",
        "version": settings.PROJECT_VERSION,
        "docs_url": "/docs",
        "openapi_url": "/openapi.json",
        "api_prefix": api_prefix
    }


@app.get("/health", summary="健康检查")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
