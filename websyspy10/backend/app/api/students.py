
from fastapi import APIRouter, Depends, HTTPException, Request, UploadFile, File, Query
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.models import User, Student
from app.schemas.schemas import (
    StudentCreate, StudentUpdate, StudentResponse,
    StudentBatchImportRequest, StudentExportRequest,
    PaginatedResponse, ApiResponse
)
from app.services.operation_log_service import OperationLogService
from app.services.dbf_service import DBFService
from app.core.config import settings
import os
import shutil

router = APIRouter(prefix="/students", tags=["学生管理"])

@router.get("", response_model=ApiResponse)
async def get_students(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    student_type: Optional[str] = None,
    department_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Student)
    
    if keyword:
        query = query.filter(
            Student.name.contains(keyword) | 
            Student.student_id.contains(keyword)
        )
    
    if student_type:
        query = query.filter(Student.student_type == student_type)
    
    if department_id:
        query = query.filter(Student.department_id == department_id)
    
    total = query.count()
    students = query.order_by(Student.id.desc())\
        .offset((page - 1) * page_size)\
        .limit(page_size)\
        .all()
    
    return ApiResponse(
        data=PaginatedResponse(
            total=total,
            page=page,
            page_size=page_size,
            data=[StudentResponse.model_validate(s) for s in students]
        )
    )

@router.get("/{student_id}", response_model=ApiResponse)
async def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    return ApiResponse(data=StudentResponse.model_validate(student))

@router.post("", response_model=ApiResponse)
async def create_student(
    request: Request,
    student_data: StudentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing = db.query(Student).filter(Student.student_id == student_data.student_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="学号已存在")
    
    db_student = Student(**student_data.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="新增",
        operation_keyword=f"新增学生: {db_student.name}({db_student.student_id})",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=StudentResponse.model_validate(db_student), message="创建成功")

@router.put("/{student_id}", response_model=ApiResponse)
async def update_student(
    request: Request,
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    update_data = student_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(student, key, value)
    
    db.commit()
    db.refresh(student)
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="修改",
        operation_keyword=f"修改学生: {student.name}({student.student_id})",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=StudentResponse.model_validate(student), message="更新成功")

@router.delete("/{student_id}", response_model=ApiResponse)
async def delete_student(
    request: Request,
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    db.delete(student)
    db.commit()
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="删除",
        operation_keyword=f"删除学生: {student.name}({student.student_id})",
        ip_address=request.client.host
    )
    
    return ApiResponse(message="删除成功")

@router.post("/import/dbf", response_model=ApiResponse)
async def import_students_dbf(
    request: Request,
    file: UploadFile = File(...),
    update_fields: Optional[str] = None,
    overwrite_existing: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    file_location = os.path.join(settings.UPLOAD_DIR, file.filename)
    
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    file_size = os.path.getsize(file_location) / 1024
    
    parsed_update_fields = update_fields.split(",") if update_fields else None
    
    result = DBFService.import_students_from_dbf(
        db=db,
        file_path=file_location,
        file_name=file.filename,
        file_size=file_size,
        operator_id=current_user.id,
        operator_name=current_user.real_name,
        update_fields=parsed_update_fields,
        overwrite_existing=overwrite_existing
    )
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="导入",
        operation_keyword=f"导入学生数据: {file.filename}",
        operation_detail=f"成功{result['success_count']}条，失败{result['fail_count']}条",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=result, message="导入完成")

@router.post("/export/dbf", response_model=ApiResponse)
async def export_students_dbf(
    request: Request,
    export_data: StudentExportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = DBFService.export_students_to_dbf(
        db=db,
        export_fields=export_data.export_fields,
        filters=export_data.filters,
        operator_id=current_user.id,
        operator_name=current_user.real_name
    )
    
    OperationLogService.create_log(
        db=db,
        user=current_user,
        operation_type="导出",
        operation_keyword=f"导出学生数据",
        operation_detail=f"共导出{result['total_count']}条数据",
        ip_address=request.client.host
    )
    
    return ApiResponse(data=result, message="导出成功")

@router.get("/download/{file_name}")
async def download_export_file(
    file_name: str,
    current_user: User = Depends(get_current_user)
):
    file_path = os.path.join(settings.EXPORT_DIR, file_name)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="文件不存在")
    return FileResponse(file_path, filename=file_name)
