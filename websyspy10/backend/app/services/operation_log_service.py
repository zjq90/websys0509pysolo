
from sqlalchemy.orm import Session
from app.models.models import OperationLog, User, Department
from app.schemas.schemas import OperationLogCreate, OperationLogQuery
from datetime import datetime
from typing import Optional

class OperationLogService:
    @staticmethod
    def create_log(
        db: Session,
        user: Optional[User],
        operation_type: str,
        operation_keyword: str,
        operation_detail: str = "",
        ip_address: str = "",
        login_location: str = ""
    ) -> OperationLog:
        log_data = OperationLogCreate(
            operation_type=operation_type,
            operation_keyword=operation_keyword,
            operation_detail=operation_detail,
            ip_address=ip_address,
            login_location=login_location
        )
        
        if user:
            log_data.operator_id = user.id
            log_data.operator_name = user.real_name
            log_data.operator_employee_id = user.employee_id
            
            if user.department_id:
                dept = db.query(Department).filter(Department.id == user.department_id).first()
                if dept:
                    log_data.operator_department = dept.name
        
        db_log = OperationLog(**log_data.model_dump())
        db.add(db_log)
        db.commit()
        db.refresh(db_log)
        return db_log

    @staticmethod
    def get_logs(db: Session, query: OperationLogQuery):
        query_obj = db.query(OperationLog)
        
        if query.operator_name:
            query_obj = query_obj.filter(OperationLog.operator_name.contains(query.operator_name))
        
        if query.operation_type:
            query_obj = query_obj.filter(OperationLog.operation_type == query.operation_type)
        
        if query.start_time:
            query_obj = query_obj.filter(OperationLog.operation_time >= query.start_time)
        
        if query.end_time:
            query_obj = query_obj.filter(OperationLog.operation_time <= query.end_time)
        
        if query.keyword:
            query_obj = query_obj.filter(
                OperationLog.operation_keyword.contains(query.keyword) | 
                OperationLog.operation_detail.contains(query.keyword)
            )
        
        total = query_obj.count()
        logs = query_obj.order_by(OperationLog.operation_time.desc())\
            .offset((query.page - 1) * query.page_size)\
            .limit(query.page_size)\
            .all()
        
        return total, logs

    @staticmethod
    def get_log_by_id(db: Session, log_id: int) -> Optional[OperationLog]:
        return db.query(OperationLog).filter(OperationLog.id == log_id).first()
