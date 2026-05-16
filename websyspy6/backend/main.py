from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from .database.database import engine, init_db
from .routers import auth, scholarship, assistant, political, loan, leave

init_db()

app = FastAPI(
    title="研究生管理系统",
    description="研究生奖助管理系统API文档",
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
app.include_router(scholarship.router)
app.include_router(assistant.router)
app.include_router(political.router)
app.include_router(loan.router)
app.include_router(leave.router)


@app.get("/")
async def root():
    return {"message": "研究生管理系统API", "docs": "/docs", "redoc": "/redoc"}


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="研究生管理系统",
        version="1.0.0",
        description="研究生奖助管理系统API文档，包含奖学金、助学金、助理岗位、政治面貌、助学贷款、请假管理等功能",
        routes=app.routes,
    )
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
