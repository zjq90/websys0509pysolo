from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import base64
import os
from database.database import get_db
from database.models import Student, User, EducationRecord, Award, Paper, Resume, InfoChangeRequest
from schemas.schemas import (
    EducationRecordCreate, EducationRecordUpdate, EducationRecordResponse,
    AwardCreate, AwardResponse,
    PaperCreate, PaperResponse,
    InfoChangeRequestCreate, InfoChangeRequestResponse
)
from utils.auth import get_current_active_user, require_role

router = APIRouter(prefix="/api/profile", tags=["个人信息"])

UPLOAD_DIR = "uploads/photos"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("/education", response_model=List[EducationRecordResponse])
def get_education_records(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        return db.query(EducationRecord).filter(EducationRecord.student_id == student.id).all()
    return []

@router.post("/education", response_model=EducationRecordResponse)
def create_education_record(
    record: EducationRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        record.student_id = student.id
    
    db_record = EducationRecord(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.put("/education/{record_id}", response_model=EducationRecordResponse)
def update_education_record(
    record_id: int,
    record_update: EducationRecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    record = db.query(EducationRecord).filter(EducationRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    for key, value in record_update.dict(exclude_unset=True).items():
        setattr(record, key, value)
    
    db.commit()
    db.refresh(record)
    return record

@router.delete("/education/{record_id}")
def delete_education_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    record = db.query(EducationRecord).filter(EducationRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    
    db.delete(record)
    db.commit()
    return {"message": "删除成功"}

@router.get("/awards", response_model=List[AwardResponse])
def get_awards(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        return db.query(Award).filter(Award.student_id == student.id).all()
    return []

@router.post("/awards", response_model=AwardResponse)
def create_award(
    award: AwardCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        award.student_id = student.id
    
    db_award = Award(**award.dict())
    db.add(db_award)
    db.commit()
    db.refresh(db_award)
    return db_award

@router.get("/papers", response_model=List[PaperResponse])
def get_papers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        return db.query(Paper).filter(Paper.student_id == student.id).all()
    return []

@router.post("/papers", response_model=PaperResponse)
def create_paper(
    paper: PaperCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        paper.student_id = student.id
    
    db_paper = Paper(**paper.dict())
    db.add(db_paper)
    db.commit()
    db.refresh(db_paper)
    return db_paper

@router.post("/photo")
async def upload_photo(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="只有学生可以上传照片")
    
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")
    
    content = await file.read()
    filename = f"{student.student_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    filepath = os.path.join(UPLOAD_DIR, filename)
    
    with open(filepath, "wb") as f:
        f.write(content)
    
    student.photo = filepath
    student.updated_at = datetime.now()
    db.commit()
    
    return {"message": "照片上传成功", "photo_path": filepath}

@router.post("/info-change", response_model=InfoChangeRequestResponse)
def apply_info_change(
    request: InfoChangeRequestCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if not student:
            raise HTTPException(status_code=404, detail="学生信息不存在")
        request.student_id = student.id
    
    db_request = InfoChangeRequest(**request.dict())
    db_request.status = "待审核"
    db_request.apply_date = datetime.now()
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@router.get("/info-change")
def get_info_change_requests(
    status: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(InfoChangeRequest)
    
    if current_user.role == "student":
        student = db.query(Student).filter(Student.user_id == current_user.id).first()
        if student:
            query = query.filter(InfoChangeRequest.student_id == student.id)
    
    if status:
        query = query.filter(InfoChangeRequest.status == status)
    
    return query.all()

@router.put("/info-change/{request_id}/approve")
def approve_info_change(
    request_id: int,
    status: str = "已通过",
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    request = db.query(InfoChangeRequest).filter(InfoChangeRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="申请不存在")
    
    request.status = status
    request.approve_date = datetime.now()
    request.approver_id = current_user.id
    
    if status == "已通过" and request.field_name:
        student = db.query(Student).filter(Student.id == request.student_id).first()
        if student and hasattr(student, request.field_name):
            setattr(student, request.field_name, request.new_value)
    
    db.commit()
    return {"message": "审核完成"}
