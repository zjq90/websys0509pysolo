from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
import pandas as pd
from io import BytesIO

from ..database import get_db
from .. import models, schemas
from ..auth import get_current_admin_user, get_current_student_user

router = APIRouter(prefix="/api/students", tags=["学生管理"])


@router.post("/", response_model=schemas.StudentResponse, dependencies=[Depends(get_current_admin_user)])
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    db_student = db.query(models.Student).filter(
        models.Student.student_id == student.student_id
    ).first()
    if db_student:
        raise HTTPException(status_code=400, detail="Student ID already exists")
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.get("/", response_model=List[schemas.StudentResponse])
def read_students(
    skip: int = 0,
    limit: int = 100,
    department: Optional[str] = None,
    major: Optional[str] = None,
    grade: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_student_user)
):
    query = db.query(models.Student)
    if department:
        query = query.filter(models.Student.department == department)
    if major:
        query = query.filter(models.Student.major == major)
    if grade:
        query = query.filter(models.Student.grade == grade)
    students = query.offset(skip).limit(limit).all()
    return students


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_student_user)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.get("/student-no/{student_no}", response_model=schemas.StudentResponse)
def read_student_by_no(student_no: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_student_user)):
    student = db.query(models.Student).filter(models.Student.student_id == student_no).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}", response_model=schemas.StudentResponse, dependencies=[Depends(get_current_admin_user)])
def update_student(student_id: int, student_update: schemas.StudentCreate, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    for field, value in student_update.dict(exclude_unset=True).items():
        setattr(student, field, value)
    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}", dependencies=[Depends(get_current_admin_user)])
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    student.status = "已删除"
    db.commit()
    return {"message": "Student deleted successfully"}


@router.post("/import", dependencies=[Depends(get_current_admin_user)])
async def import_students(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Only Excel files are allowed")
    contents = await file.read()
    df = pd.read_excel(BytesIO(contents))
    imported_count = 0
    error_count = 0
    errors = []
    for index, row in df.iterrows():
        try:
            student_data = schemas.StudentCreate(
                student_id=str(row.get('学号', '')),
                name=str(row.get('姓名', '')),
                gender=str(row.get('性别', '')),
                department=str(row.get('院系', '')),
                major=str(row.get('专业', '')),
                grade=str(row.get('年级', '')),
                education_type=str(row.get('培养类型', '硕士')),
                study_length=int(row.get('学制', 3)),
                tutor=str(row.get('导师', '')),
                email=str(row.get('邮箱', '')),
                phone=str(row.get('电话', ''))
            )
            existing = db.query(models.Student).filter(
                models.Student.student_id == student_data.student_id
            ).first()
            if existing:
                error_count += 1
                errors.append(f"Row {index + 2}: Student ID {student_data.student_id} already exists")
                continue
            db_student = models.Student(**student_data.dict())
            db.add(db_student)
            imported_count += 1
        except Exception as e:
            error_count += 1
            errors.append(f"Row {index + 2}: {str(e)}")
    db.commit()
    return {
        "message": "Import completed",
        "imported_count": imported_count,
        "error_count": error_count,
        "errors": errors
    }
