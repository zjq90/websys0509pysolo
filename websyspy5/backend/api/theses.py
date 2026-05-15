
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime
import os
from database.session import get_db
from database.models import Thesis, Student, User, PlagiarismCheck
from schemas.schemas import (
    ThesisCreate, ThesisUpdate, ThesisResponse,
    PlagiarismCheckCreate, PlagiarismCheckUpdate, PlagiarismCheckResponse,
    ThesisStatus, PlagiarismStatus, UserRole
)
from core.security import require_role, get_current_active_user

router = APIRouter(prefix="/theses", tags=["论文管理"])

UPLOAD_DIR = "uploads/theses"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/", response_model=ThesisResponse, status_code=status.HTTP_201_CREATED)
def create_thesis(
    thesis: ThesisCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN, UserRole.STUDENT]))
):
    db_thesis = Thesis(**thesis.dict())
    db.add(db_thesis)
    db.commit()
    db.refresh(db_thesis)
    return db_thesis


@router.get("/", response_model=List[ThesisResponse])
def get_theses(
    skip: int = 0,
    limit: int = 100,
    student_id: Optional[int] = None,
    status: Optional[ThesisStatus] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(Thesis)
    if student_id:
        query = query.filter(Thesis.student_id == student_id)
    if status:
        query = query.filter(Thesis.status == status)
    
    theses = query.offset(skip).limit(limit).all()
    return theses


@router.get("/my-thesis")
def get_my_thesis(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT]))
):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="未找到学生信息")
    
    thesis = db.query(Thesis).filter(Thesis.student_id == student.id).first()
    return thesis


@router.get("/{thesis_id}", response_model=ThesisResponse)
def get_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    return thesis


@router.put("/{thesis_id}", response_model=ThesisResponse)
def update_thesis(
    thesis_id: int,
    thesis_update: ThesisUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    update_data = thesis_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_thesis, key, value)
    
    db.commit()
    db.refresh(db_thesis)
    return db_thesis


@router.delete("/{thesis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db.delete(db_thesis)
    db.commit()
    return None


@router.post("/{thesis_id}/submit")
def submit_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT, UserRole.ADMIN]))
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db_thesis.status = ThesisStatus.SUBMITTED
    db_thesis.submission_date = date.today()
    db.commit()
    return {"message": "论文提交成功"}


@router.post("/{thesis_id}/college-review")
def college_review_thesis(
    thesis_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.COLLEGE_ADMIN, UserRole.ADMIN]))
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db_thesis.college_review_date = date.today()
    db_thesis.college_reviewer = current_user.username
    db_thesis.college_review_comment = comment
    
    if approved:
        db_thesis.status = ThesisStatus.UNIVERSITY_REVIEW
    else:
        db_thesis.status = ThesisStatus.REJECTED
    
    db.commit()
    return {"message": "学院审核完成"}


@router.post("/{thesis_id}/university-review")
def university_review_thesis(
    thesis_id: int,
    approved: bool,
    comment: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN]))
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db_thesis.university_review_date = date.today()
    db_thesis.university_reviewer = current_user.username
    db_thesis.university_review_comment = comment
    
    if approved:
        db_thesis.status = ThesisStatus.APPROVED
    else:
        db_thesis.status = ThesisStatus.REJECTED
    
    db.commit()
    return {"message": "学校审核完成"}


@router.post("/{thesis_id}/upload")
async def upload_thesis_file(
    thesis_id: int,
    file_type: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.STUDENT, UserRole.ADMIN]))
):
    db_thesis = db.query(Thesis).filter(Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    file_ext = os.path.splitext(file.filename)[1]
    new_filename = f"thesis_{thesis_id}_{file_type}_{int(datetime.now().timestamp())}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, new_filename)
    
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    
    if file_type == "pdf":
        db_thesis.file_path_pdf = file_path
    elif file_type == "word":
        db_thesis.file_path_word = file_path
    elif file_type == "archive":
        db_thesis.file_path_pdf = file_path
        db_thesis.is_archive_submitted = True
        db_thesis.archive_submission_date = date.today()
    
    db.commit()
    return {"message": "文件上传成功", "file_path": file_path}


@router.post("/{thesis_id}/plagiarism-check", response_model=PlagiarismCheckResponse)
def create_plagiarism_check(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    existing = db.query(PlagiarismCheck).filter(PlagiarismCheck.thesis_id == thesis_id).first()
    if existing:
        return existing
    
    plagarism_check = PlagiarismCheck(
        thesis_id=thesis_id,
        status=PlagiarismStatus.PENDING,
        submission_date=date.today()
    )
    db.add(plagarism_check)
    db.commit()
    db.refresh(plagarism_check)
    return plagarism_check


@router.get("/{thesis_id}/plagiarism-check", response_model=PlagiarismCheckResponse)
def get_plagiarism_check(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    plagarism_check = db.query(PlagiarismCheck).filter(PlagiarismCheck.thesis_id == thesis_id).first()
    if not plagarism_check:
        raise HTTPException(status_code=404, detail="查重记录不存在")
    return plagarism_check


@router.put("/plagiarism-check/{check_id}", response_model=PlagiarismCheckResponse)
def update_plagiarism_check(
    check_id: int,
    check_update: PlagiarismCheckUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    db_check = db.query(PlagiarismCheck).filter(PlagiarismCheck.id == check_id).first()
    if not db_check:
        raise HTTPException(status_code=404, detail="查重记录不存在")
    
    update_data = check_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_check, key, value)
    
    db_check.result_import_date = date.today()
    db.commit()
    db.refresh(db_check)
    return db_check


@router.post("/plagiarism-check/batch-export")
def batch_export_plagiarism_checks(
    thesis_ids: List[int],
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.COLLEGE_ADMIN]))
):
    checks = db.query(PlagiarismCheck).filter(PlagiarismCheck.thesis_id.in_(thesis_ids)).all()
    
    export_data = []
    for check in checks:
        export_data.append({
            "thesis_id": check.thesis_id,
            "thesis_title": check.thesis.title,
            "student_name": check.thesis.student.name,
            "student_id": check.thesis.student.student_id,
            "similarity_rate": check.similarity_rate,
            "status": check.status.value,
            "check_date": check.check_date.isoformat() if check.check_date else None
        })
    
    return {"data": export_data, "count": len(export_data)}
