from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from datetime import datetime

from database import get_db
import models
import schemas
from security import require_role, get_current_active_user

router = APIRouter()


@router.post("/", response_model=schemas.ThesisResponse)
def create_thesis(
    thesis: schemas.ThesisCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    existing_thesis = db.query(models.Thesis).filter(
        models.Thesis.student_id == thesis.student_id
    ).first()
    if existing_thesis:
        raise HTTPException(status_code=400, detail="学生已有论文记录")

    db_thesis = models.Thesis(**thesis.dict(), status=models.ThesisStatus.DRAFT)
    db.add(db_thesis)
    db.commit()
    db.refresh(db_thesis)
    return db_thesis


@router.get("/", response_model=List[schemas.ThesisResponse])
def read_theses(
    skip: int = 0,
    limit: int = 100,
    student_id: int = None,
    status: models.ThesisStatus = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Thesis).options(
        joinedload(models.Thesis.student).joinedload(models.Student.user)
    )
    if student_id:
        query = query.filter(models.Thesis.student_id == student_id)
    if status:
        query = query.filter(models.Thesis.status == status)
    theses = query.offset(skip).limit(limit).all()
    return theses


@router.get("/my/thesis", response_model=schemas.ThesisResponse)
def read_my_thesis(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生信息不存在")

    thesis = db.query(models.Thesis).options(
        joinedload(models.Thesis.student).joinedload(models.Student.user)
    ).filter(models.Thesis.student_id == student.id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文记录不存在")
    return thesis


@router.get("/{thesis_id}", response_model=schemas.ThesisResponse)
def read_thesis(thesis_id: int, db: Session = Depends(get_db)):
    thesis = db.query(models.Thesis).options(
        joinedload(models.Thesis.student).joinedload(models.Student.user)
    ).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")
    return thesis


@router.put("/{thesis_id}/proposal")
def update_thesis_proposal(
    thesis_id: int,
    proposal_data: schemas.ThesisProposalUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")

    if thesis.status not in [models.ThesisStatus.DRAFT, models.ThesisStatus.PROPOSAL_REJECTED]:
        raise HTTPException(status_code=400, detail="开题报告已提交，无法修改")

    thesis.proposal_title = proposal_data.proposal_title
    thesis.proposal_content = proposal_data.proposal_content
    thesis.status = models.ThesisStatus.PROPOSAL_SUBMITTED
    thesis.proposal_submitted_at = datetime.utcnow()
    db.commit()
    return {"message": "开题报告已提交"}


@router.post("/{thesis_id}/proposal/approve")
def approve_proposal(
    thesis_id: int,
    review: schemas.ThesisReview,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.TEACHER, models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")

    if thesis.status != models.ThesisStatus.PROPOSAL_SUBMITTED:
        raise HTTPException(status_code=400, detail="开题报告状态不正确")

    if review.approved:
        thesis.status = models.ThesisStatus.PROPOSAL_APPROVED
        thesis.proposal_approved_at = datetime.utcnow()
    else:
        thesis.status = models.ThesisStatus.PROPOSAL_REJECTED
    thesis.proposal_comment = review.comment
    db.commit()
    return {"message": "审核完成"}


@router.put("/{thesis_id}/midterm")
def update_midterm_report(
    thesis_id: int,
    midterm_data: schemas.ThesisMidtermUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.STUDENT, models.UserRole.ADMIN))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")

    if thesis.status != models.ThesisStatus.PROPOSAL_APPROVED:
        raise HTTPException(status_code=400, detail="请先通过开题报告")

    thesis.midterm_report_content = midterm_data.midterm_report_content
    thesis.midterm_submitted_at = datetime.utcnow()
    thesis.status = models.ThesisStatus.MIDTERM_SUBMITTED
    db.commit()
    return {"message": "中期报告已提交"}


@router.post("/{thesis_id}/midterm/review")
def review_midterm(
    thesis_id: int,
    review: schemas.ThesisReview,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.TEACHER, models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")

    if thesis.status != models.ThesisStatus.MIDTERM_SUBMITTED:
        raise HTTPException(status_code=400, detail="中期报告状态不正确")

    if review.approved:
        thesis.status = models.ThesisStatus.MIDTERM_PASSED
    else:
        thesis.status = models.ThesisStatus.MIDTERM_FAILED
    thesis.midterm_comment = review.comment
    db.commit()
    return {"message": "中期审核完成"}


@router.post("/{thesis_id}/complete")
def complete_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_role(models.UserRole.ADMIN, models.UserRole.DEPARTMENT_ADMIN))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if thesis is None:
        raise HTTPException(status_code=404, detail="论文不存在")

    thesis.status = models.ThesisStatus.COMPLETED
    db.commit()
    return {"message": "论文已完成"}
