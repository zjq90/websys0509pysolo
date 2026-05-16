from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Department
from schemas.schemas import Department as DepartmentSchema, DepartmentCreate, DepartmentUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/departments")


@router.get("/", response_model=List[DepartmentSchema])
def get_departments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    departments = db.query(Department).order_by(Department.sort_order).offset(skip).limit(limit).all()
    return departments


@router.get("/tree")
def get_department_tree(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    all_depts = db.query(Department).filter(Department.is_active == True).order_by(Department.sort_order).all()
    
    dept_dict = {}
    root_depts = []
    
    for dept in all_depts:
        dept_data = {
            "id": dept.id,
            "name": dept.name,
            "code": dept.code,
            "description": dept.description,
            "children": []
        }
        dept_dict[dept.id] = dept_data
        
        if dept.parent_id is None:
            root_depts.append(dept_data)
        else:
            if dept.parent_id in dept_dict:
                dept_dict[dept.parent_id]["children"].append(dept_data)
    
    return root_depts


@router.get("/{dept_id}", response_model=DepartmentSchema)
def get_department(
    dept_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="部门不存在")
    return dept


@router.post("/", response_model=DepartmentSchema)
def create_department(
    dept_in: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_dept = db.query(Department).filter(Department.code == dept_in.code).first()
    if db_dept:
        raise HTTPException(status_code=400, detail="部门编码已存在")
    
    dept = Department(**dept_in.model_dump())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept


@router.put("/{dept_id}", response_model=DepartmentSchema)
def update_department(
    dept_id: int,
    dept_in: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="部门不存在")
    
    update_data = dept_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(dept, field, value)
    
    db.commit()
    db.refresh(dept)
    return dept


@router.delete("/{dept_id}")
def delete_department(
    dept_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="部门不存在")
    
    children = db.query(Department).filter(Department.parent_id == dept_id).all()
    for child in children:
        child.parent_id = None
    
    db.delete(dept)
    db.commit()
    return {"message": "删除成功"}
