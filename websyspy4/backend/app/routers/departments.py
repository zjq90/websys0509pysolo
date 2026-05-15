from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter(prefix="/departments", tags=["院系管理"])


@router.post("/", response_model=schemas.DepartmentResponse)
def create_department(dept: schemas.DepartmentCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_dept = crud.get_department_by_code(db, code=dept.code)
    if db_dept:
        raise HTTPException(status_code=400, detail="院系代码已存在")
    return crud.create_department(db=db, dept=dept)


@router.get("/", response_model=List[schemas.DepartmentResponse])
def read_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    departments = crud.get_departments(db, skip=skip, limit=limit)
    return departments


@router.get("/{dept_id}", response_model=schemas.DepartmentResponse)
def read_department(dept_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    db_dept = crud.get_department(db, dept_id=dept_id)
    if db_dept is None:
        raise HTTPException(status_code=404, detail="院系不存在")
    return db_dept


@router.put("/{dept_id}", response_model=schemas.DepartmentResponse)
def update_department(dept_id: int, dept_update: schemas.DepartmentCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_dept = crud.update_department(db, dept_id=dept_id, dept_update=dept_update)
    if db_dept is None:
        raise HTTPException(status_code=404, detail="院系不存在")
    return db_dept


@router.delete("/{dept_id}", response_model=schemas.DepartmentResponse)
def delete_department(dept_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_dept = crud.delete_department(db, dept_id=dept_id)
    if db_dept is None:
        raise HTTPException(status_code=404, detail="院系不存在")
    return db_dept
