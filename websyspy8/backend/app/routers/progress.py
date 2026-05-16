from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from ..database import get_db
from .. import models, schemas
from ..auth import get_current_admin_user, get_current_student_user, get_current_user

router = APIRouter(prefix="/api/progress", tags=["进度流程"])


@router.post("/processes", response_model=schemas.ProgressProcessResponse, dependencies=[Depends(get_current_admin_user)])
def create_progress_process(process: schemas.ProgressProcessCreate, db: Session = Depends(get_db)):
    db_process = models.ProgressProcess(**process.dict())
    db.add(db_process)
    db.commit()
    db.refresh(db_process)
    return db_process


@router.get("/processes", response_model=List[schemas.ProgressProcessResponse])
def read_progress_processes(
    skip: int = 0,
    limit: int = 100,
    process_type: Optional[str] = None,
    student_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    query = db.query(models.ProgressProcess)
    if process_type:
        query = query.filter(models.ProgressProcess.process_type == process_type)
    if status:
        query = query.filter(models.ProgressProcess.status == status)
    if current_user.role == "student":
        student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
        if student:
            query = query.filter(models.ProgressProcess.student_id == student.id)
    elif student_id:
        query = query.filter(models.ProgressProcess.student_id == student_id)
    processes = query.order_by(models.ProgressProcess.created_at.desc()).offset(skip).limit(limit).all()
    return processes


@router.get("/processes/{process_id}", response_model=schemas.ProgressDetailResponse)
def read_progress_process_detail(
    process_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    process = db.query(models.ProgressProcess).filter(models.ProgressProcess.id == process_id).first()
    if process is None:
        raise HTTPException(status_code=404, detail="Progress process not found")
    stages = db.query(models.ProgressStage).filter(
        models.ProgressStage.process_id == process_id
    ).order_by(models.ProgressStage.stage_order).all()
    return {"process": process, "stages": stages}


@router.put("/processes/{process_id}", response_model=schemas.ProgressProcessResponse, dependencies=[Depends(get_current_admin_user)])
def update_progress_process(
    process_id: int,
    process_update: schemas.ProgressProcessCreate,
    db: Session = Depends(get_db)
):
    process = db.query(models.ProgressProcess).filter(models.ProgressProcess.id == process_id).first()
    if process is None:
        raise HTTPException(status_code=404, detail="Progress process not found")
    for field, value in process_update.dict(exclude_unset=True).items():
        setattr(process, field, value)
    db.commit()
    db.refresh(process)
    return process


@router.delete("/processes/{process_id}", dependencies=[Depends(get_current_admin_user)])
def delete_progress_process(process_id: int, db: Session = Depends(get_db)):
    process = db.query(models.ProgressProcess).filter(models.ProgressProcess.id == process_id).first()
    if process is None:
        raise HTTPException(status_code=404, detail="Progress process not found")
    process.status = "已取消"
    db.commit()
    return {"message": "Progress process deleted successfully"}


@router.post("/stages", response_model=schemas.ProgressStageResponse, dependencies=[Depends(get_current_admin_user)])
def create_progress_stage(stage: schemas.ProgressStageCreate, db: Session = Depends(get_db)):
    db_stage = models.ProgressStage(**stage.dict())
    db.add(db_stage)
    db.commit()
    db.refresh(db_stage)
    return db_stage


@router.get("/stages/{stage_id}", response_model=schemas.ProgressStageResponse)
def read_progress_stage(
    stage_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    stage = db.query(models.ProgressStage).filter(models.ProgressStage.id == stage_id).first()
    if stage is None:
        raise HTTPException(status_code=404, detail="Progress stage not found")
    return stage


@router.put("/stages/{stage_id}", response_model=schemas.ProgressStageResponse, dependencies=[Depends(get_current_admin_user)])
def update_progress_stage(
    stage_id: int,
    stage_update: schemas.ProgressStageCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    stage = db.query(models.ProgressStage).filter(models.ProgressStage.id == stage_id).first()
    if stage is None:
        raise HTTPException(status_code=404, detail="Progress stage not found")
    for field, value in stage_update.dict(exclude_unset=True).items():
        setattr(stage, field, value)
    stage.handler_id = current_user.id
    stage.handler_name = current_user.real_name
    db.commit()
    db.refresh(stage)
    return stage


@router.put("/stages/{stage_id}/start", response_model=schemas.ProgressStageResponse)
def start_progress_stage(
    stage_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    stage = db.query(models.ProgressStage).filter(models.ProgressStage.id == stage_id).first()
    if stage is None:
        raise HTTPException(status_code=404, detail="Progress stage not found")
    stage.status = "进行中"
    stage.start_time = datetime.now()
    stage.handler_id = current_user.id
    stage.handler_name = current_user.real_name
    db.commit()
    db.refresh(stage)
    return stage


@router.put("/stages/{stage_id}/complete", response_model=schemas.ProgressStageResponse)
def complete_progress_stage(
    stage_id: int,
    note: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    stage = db.query(models.ProgressStage).filter(models.ProgressStage.id == stage_id).first()
    if stage is None:
        raise HTTPException(status_code=404, detail="Progress stage not found")
    stage.status = "已完成"
    stage.end_time = datetime.now()
    stage.handler_id = current_user.id
    stage.handler_name = current_user.real_name
    if note:
        stage.note = note
    db.commit()
    db.refresh(stage)
    process = db.query(models.ProgressProcess).filter(models.ProgressProcess.id == stage.process_id).first()
    if process:
        all_stages = db.query(models.ProgressStage).filter(
            models.ProgressStage.process_id == stage.process_id
        ).all()
        completed_stages = [s for s in all_stages if s.status == "已完成"]
        if len(completed_stages) == len(all_stages):
            process.status = "已完成"
            process.actual_end_time = datetime.now()
        else:
            next_stage = next((s for s in all_stages if s.stage_order > stage.stage_order and s.status == "待处理"), None)
            if next_stage:
                process.current_stage = next_stage.stage_name
        db.commit()
    return stage


@router.post("/thesis/init", dependencies=[Depends(get_current_admin_user)])
def init_thesis_process(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    existing = db.query(models.ProgressProcess).filter(
        models.ProgressProcess.student_id == student_id,
        models.ProgressProcess.process_type == "thesis",
        models.ProgressProcess.status.in_(["进行中", "待处理"])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Thesis process already exists for this student")
    process = models.ProgressProcess(
        process_type="thesis",
        process_name="论文答辩流程",
        student_id=student_id,
        current_stage="选题申报",
        status="进行中",
        start_time=datetime.now()
    )
    db.add(process)
    db.flush()
    stages = [
        models.ProgressStage(process_id=process.id, stage_name="选题申报", stage_order=1, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="开题报告", stage_order=2, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="中期检查", stage_order=3, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="论文初稿", stage_order=4, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="论文修改", stage_order=5, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="盲审", stage_order=6, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="答辩", stage_order=7, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="最终稿提交", stage_order=8, status="待处理")
    ]
    for stage in stages:
        db.add(stage)
    db.commit()
    return {"message": "Thesis process initialized successfully", "process_id": process.id}


@router.post("/review/init", dependencies=[Depends(get_current_admin_user)])
def init_review_process(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    existing = db.query(models.ProgressProcess).filter(
        models.ProgressProcess.student_id == student_id,
        models.ProgressProcess.process_type == "review",
        models.ProgressProcess.status.in_(["进行中", "待处理"])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Review process already exists for this student")
    process = models.ProgressProcess(
        process_type="review",
        process_name="查重评审流程",
        student_id=student_id,
        current_stage="论文提交",
        status="进行中",
        start_time=datetime.now()
    )
    db.add(process)
    db.flush()
    stages = [
        models.ProgressStage(process_id=process.id, stage_name="论文提交", stage_order=1, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="查重检测", stage_order=2, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="导师审核", stage_order=3, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="学院审核", stage_order=4, status="待处理"),
        models.ProgressStage(process_id=process.id, stage_name="评审完成", stage_order=5, status="待处理")
    ]
    for stage in stages:
        db.add(stage)
    db.commit()
    return {"message": "Review process initialized successfully", "process_id": process.id}
