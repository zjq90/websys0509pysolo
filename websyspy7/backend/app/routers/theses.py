from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/theses", tags=["学位论文管理"])


@router.get("/", response_model=List[schemas.ThesisResponse])
def get_theses(
    status: Optional[str] = None,
    student_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    query = db.query(models.Thesis)
    if status:
        query = query.filter(models.Thesis.status == status)
    if student_id:
        query = query.filter(models.Thesis.student_id == student_id)
    theses = query.offset(skip).limit(limit).all()
    return theses


@router.get("/{thesis_id}", response_model=schemas.ThesisDetailResponse)
def get_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if not thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    return thesis


@router.post("/", response_model=schemas.ThesisResponse)
def create_thesis(
    thesis: schemas.ThesisCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_thesis = models.Thesis(**thesis.dict())
    db.add(db_thesis)
    db.commit()
    db.refresh(db_thesis)
    return db_thesis


@router.put("/{thesis_id}", response_model=schemas.ThesisResponse)
def update_thesis(
    thesis_id: int,
    thesis_update: schemas.ThesisUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    update_data = thesis_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_thesis, field, value)
    
    db.commit()
    db.refresh(db_thesis)
    return db_thesis


@router.post("/{thesis_id}/reviews", response_model=schemas.ThesisReviewResponse)
def create_thesis_review(
    thesis_id: int,
    review: schemas.ThesisReviewCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.require_role("admin"))
):
    thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if not thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db_review = models.ThesisReview(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


@router.get("/{thesis_id}/reviews", response_model=List[schemas.ThesisReviewResponse])
def get_thesis_reviews(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    reviews = db.query(models.ThesisReview).filter(models.ThesisReview.thesis_id == thesis_id).all()
    return reviews


@router.put("/reviews/{review_id}", response_model=schemas.ThesisReviewResponse)
def update_thesis_review(
    review_id: int,
    review_update: schemas.ThesisReviewUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_review = db.query(models.ThesisReview).filter(models.ThesisReview.id == review_id).first()
    if not db_review:
        raise HTTPException(status_code=404, detail="评审记录不存在")
    
    update_data = review_update.dict(exclude_unset=True)
    if "score" in update_data and update_data["score"] is not None:
        update_data["status"] = "已评审"
        update_data["review_date"] = date.today()
    
    for field, value in update_data.items():
        setattr(db_review, field, value)
    
    db.commit()
    db.refresh(db_review)
    return db_review


@router.delete("/{thesis_id}")
def delete_thesis(
    thesis_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.require_role("admin"))
):
    db_thesis = db.query(models.Thesis).filter(models.Thesis.id == thesis_id).first()
    if not db_thesis:
        raise HTTPException(status_code=404, detail="论文不存在")
    
    db.query(models.ThesisReview).filter(models.ThesisReview.thesis_id == thesis_id).delete()
    db.delete(db_thesis)
    db.commit()
    return {"message": "删除成功"}
