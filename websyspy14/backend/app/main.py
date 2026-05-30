from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, topic_proposal, academic_seminar, mid_term_report, academic_exchange, departure_assessment, departure_material
from app.seed import seed_data

Base.metadata.create_all(bind=engine)

seed_data()

app = FastAPI(
    title="博士后在站管理系统 API",
    description="博士后在站管理系统后端接口文档，包含开题管理、学术报告会、中期汇报、学术交流项目、出站考核、出站资料等模块",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(topic_proposal.router)
app.include_router(academic_seminar.router)
app.include_router(mid_term_report.router)
app.include_router(academic_exchange.router)
app.include_router(departure_assessment.router)
app.include_router(departure_material.router)


@app.get("/", summary="系统首页")
def root():
    return {"message": "博士后在站管理系统 API", "docs": "/docs"}
