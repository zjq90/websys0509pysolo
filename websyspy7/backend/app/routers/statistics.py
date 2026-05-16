from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from typing import List
from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/statistics", tags=["数据统计分析"])


@router.get("/", response_model=schemas.StatisticsResponse)
def get_statistics(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    total_students = db.query(models.Student).count()
    total_disciplines = db.query(models.Discipline).count()
    total_theses = db.query(models.Thesis).count()

    enrollment_trend = db.query(
        models.Enrollment.year,
        func.sum(models.Enrollment.plan_count).label("plan_count"),
        func.sum(models.Enrollment.actual_count).label("actual_count"),
        func.sum(models.Enrollment.admitted_count).label("admitted_count")
    ).group_by(models.Enrollment.year).order_by(models.Enrollment.year).all()

    discipline_distribution = db.query(
        models.Discipline.name,
        func.count(models.Student.id).label("student_count")
    ).outerjoin(models.Student).group_by(models.Discipline.id).all()

    graduation_statistics = db.query(
        models.Graduation.status,
        func.count(models.Graduation.id).label("count")
    ).group_by(models.Graduation.status).all()

    review_statistics = db.query(
        models.ThesisReview.status,
        func.count(models.ThesisReview.id).label("count")
    ).group_by(models.ThesisReview.status).all()

    return {
        "total_students": total_students,
        "total_disciplines": total_disciplines,
        "total_theses": total_theses,
        "enrollment_trend": [
            {"year": row.year, "plan_count": row.plan_count or 0, 
             "actual_count": row.actual_count or 0, "admitted_count": row.admitted_count or 0}
            for row in enrollment_trend
        ],
        "discipline_distribution": [
            {"name": row.name, "student_count": row.student_count or 0}
            for row in discipline_distribution
        ],
        "graduation_statistics": [
            {"status": row.status, "count": row.count}
            for row in graduation_statistics
        ],
        "review_statistics": [
            {"status": row.status, "count": row.count}
            for row in review_statistics
        ]
    }


@router.get("/students")
def get_student_statistics(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    by_status = db.query(
        models.Student.status,
        func.count(models.Student.id).label("count")
    ).group_by(models.Student.status).all()

    by_degree_type = db.query(
        models.Student.degree_type,
        func.count(models.Student.id).label("count")
    ).group_by(models.Student.degree_type).all()

    by_grade = db.query(
        models.Student.grade,
        func.count(models.Student.id).label("count")
    ).group_by(models.Student.grade).order_by(models.Student.grade).all()

    return {
        "by_status": [{"status": s.status, "count": s.count} for s in by_status],
        "by_degree_type": [{"degree_type": s.degree_type, "count": s.count} for s in by_degree_type],
        "by_grade": [{"grade": s.grade, "count": s.count} for s in by_grade]
    }


@router.get("/enrollments")
def get_enrollment_statistics(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    enrollments = db.query(
        models.Enrollment.year,
        models.Discipline.name,
        models.Enrollment.plan_count,
        models.Enrollment.actual_count,
        models.Enrollment.admitted_count
    ).join(models.Discipline).all()

    return [
        {
            "year": e.year,
            "discipline": e.name,
            "plan_count": e.plan_count,
            "actual_count": e.actual_count,
            "admitted_count": e.admitted_count
        }
        for e in enrollments
    ]
