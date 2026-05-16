
import os
import tempfile
from typing import List, Dict, Any, Tuple
from datetime import datetime
from sqlalchemy.orm import Session
from dbfread import DBF
from dbf import Table, DbfError, READ_WRITE
from app.core.config import settings
from app.models.models import Student, DataImportExportRecord, Department
from app.schemas.schemas import StudentCreate, StudentUpdate
import json

class DBFService:
    STUDENT_FIELD_MAPPING = {
        '学号': 'student_id',
        '姓名': 'name',
        '性别': 'gender',
        '出生日期': 'birthday',
        '身份证号': 'id_card',
        '院系': 'department_name',
        '专业': 'major',
        '学生类别': 'student_type',
        '入学日期': 'enrollment_date',
        '毕业日期': 'graduation_date',
        '学位': 'degree',
        '学历': 'education_level',
        '状态': 'status',
        '导师': 'tutor',
        '电话': 'phone',
        '邮箱': 'email',
        '地址': 'address',
        '政治面貌': 'political_status',
        '国籍': 'nationality',
        '籍贯': 'native_place',
        '婚姻状况': 'marital_status',
        '工作单位': 'company'
    }

    @staticmethod
    def import_students_from_dbf(
        db: Session,
        file_path: str,
        file_name: str,
        file_size: float,
        operator_id: int = None,
        operator_name: str = None,
        update_fields: List[str] = None,
        overwrite_existing: bool = False
    ) -> Dict[str, Any]:
        record = DataImportExportRecord(
            type='import',
            data_type='学籍',
            file_name=file_name,
            file_size=file_size,
            operator_id=operator_id,
            operator_name=operator_name,
            status='processing'
        )
        db.add(record)
        db.commit()

        try:
            start_time = datetime.now()
            
            dbf = DBF(file_path, encoding='utf-8', char_decode_errors='ignore')
            
            total_count = len(dbf)
            success_count = 0
            fail_count = 0
            errors = []
            
            department_cache = {}
            for dept in db.query(Department).all():
                department_cache[dept.name] = dept.id

            for idx, dbf_record in enumerate(dbf):
                try:
                    student_data = DBFService._parse_student_record(dbf_record, department_cache, db)
                    
                    existing_student = db.query(Student).filter(
                        Student.student_id == student_data['student_id']
                    ).first()
                    
                    if existing_student:
                        if overwrite_existing:
                            if update_fields:
                                for field in update_fields:
                                    if field in student_data:
                                        setattr(existing_student, field, student_data[field])
                            else:
                                for key, value in student_data.items():
                                    if key != 'student_id' and value is not None:
                                        setattr(existing_student, key, value)
                        else:
                            fail_count += 1
                            errors.append(f"行 {idx + 1}: 学号 {student_data['student_id']} 已存在")
                            continue
                    else:
                        db_student = Student(**student_data)
                        db.add(db_student)
                    
                    success_count += 1
                    
                    if success_count % 100 == 0:
                        db.commit()
                    
                except Exception as e:
                    fail_count += 1
                    errors.append(f"行 {idx + 1}: {str(e)}")
            
            db.commit()
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            record.total_count = total_count
            record.success_count = success_count
            record.fail_count = fail_count
            record.status = 'completed'
            record.end_time = end_time
            record.file_path = file_path
            
            if errors:
                record.error_message = json.dumps(errors[:100], ensure_ascii=False)
            
            db.commit()
            
            return {
                'record_id': record.id,
                'total_count': total_count,
                'success_count': success_count,
                'fail_count': fail_count,
                'duration': duration,
                'errors': errors[:100]
            }
            
        except Exception as e:
            record.status = 'failed'
            record.error_message = str(e)
            record.end_time = datetime.now()
            db.commit()
            raise

    @staticmethod
    def _parse_student_record(
        dbf_record: Dict[str, Any],
        department_cache: Dict[str, int],
        db: Session
    ) -> Dict[str, Any]:
        result = {}
        
        for dbf_field, model_field in DBFService.STUDENT_FIELD_MAPPING.items():
            if dbf_field in dbf_record:
                value = dbf_record[dbf_field]
                
                if model_field == 'department_name':
                    if value and value in department_cache:
                        result['department_id'] = department_cache[value]
                    elif value:
                        dept = Department(name=value, code=f"DEPT_{len(department_cache) + 1}")
                        db.add(dept)
                        db.flush()
                        department_cache[value] = dept.id
                        result['department_id'] = dept.id
                else:
                    if isinstance(value, str):
                        value = value.strip()
                    result[model_field] = value
        
        if 'student_id' not in result or not result['student_id']:
            raise ValueError("缺少学号字段")
        
        if 'name' not in result or not result['name']:
            raise ValueError("缺少姓名字段")
        
        return result

    @staticmethod
    def export_students_to_dbf(
        db: Session,
        export_fields: List[str] = None,
        filters: Dict[str, Any] = None,
        operator_id: int = None,
        operator_name: str = None
    ) -> Dict[str, Any]:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"students_export_{timestamp}.dbf"
        file_path = os.path.join(settings.EXPORT_DIR, file_name)
        
        record = DataImportExportRecord(
            type='export',
            data_type='学籍',
            file_name=file_name,
            operator_id=operator_id,
            operator_name=operator_name,
            status='processing'
        )
        db.add(record)
        db.commit()

        try:
            start_time = datetime.now()
            
            query = db.query(Student)
            
            if filters:
                for key, value in filters.items():
                    if hasattr(Student, key):
                        if isinstance(value, str):
                            query = query.filter(getattr(Student, key).contains(value))
                        else:
                            query = query.filter(getattr(Student, key) == value)
            
            students = query.all()
            total_count = len(students)
            
            all_fields = [
                'student_id', 'name', 'gender', 'birthday', 'id_card',
                'department_name', 'major', 'student_type', 'enrollment_date',
                'graduation_date', 'degree', 'education_level', 'status',
                'tutor', 'phone', 'email', 'address', 'political_status',
                'nationality', 'native_place', 'marital_status', 'company'
            ]
            
            fields_to_export = export_fields if export_fields else all_fields
            
            field_aliases = {
                'student_id': 'stid',
                'name': 'name',
                'gender': 'gender',
                'birthday': 'bday',
                'id_card': 'idcard',
                'department_name': 'dept',
                'major': 'major',
                'student_type': 'sttype',
                'enrollment_date': 'endate',
                'graduation_date': 'grdate',
                'degree': 'degree',
                'education_level': 'edulev',
                'status': 'status',
                'tutor': 'tutor',
                'phone': 'phone',
                'email': 'email',
                'address': 'address',
                'political_status': 'polstat',
                'nationality': 'nation',
                'native_place': 'native',
                'marital_status': 'marital',
                'company': 'company'
            }
            
            dbf_field_names = []
            for field in fields_to_export:
                dbf_field_names.append(field_aliases.get(field, field[:10]))
            
            field_spec = '; '.join([f'{field} C(100)' for field in dbf_field_names])
            
            table = Table(file_path, field_spec, codepage='cp936')
            table = table.open(mode=READ_WRITE)
            
            with table:
                for student in students:
                    dbf_record = []
                    for model_field in fields_to_export:
                        if model_field == 'department_name':
                            value = student.department.name if student.department else ''
                        else:
                            value = getattr(student, model_field, '')
                        
                        if value is None:
                            value = ''
                        elif isinstance(value, datetime):
                            value = value.strftime('%Y-%m-%d')
                        elif not isinstance(value, str):
                            value = str(value)
                        
                        dbf_record.append(value[:100])
                    
                    table.append(tuple(dbf_record))
            
            file_size = os.path.getsize(file_path) / 1024
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            record.total_count = total_count
            record.success_count = total_count
            record.fail_count = 0
            record.status = 'completed'
            record.end_time = end_time
            record.file_size = file_size
            record.file_path = file_path
            db.commit()
            
            return {
                'record_id': record.id,
                'file_name': file_name,
                'file_path': file_path,
                'total_count': total_count,
                'duration': duration
            }
            
        except Exception as e:
            record.status = 'failed'
            record.error_message = str(e)
            record.end_time = datetime.now()
            db.commit()
            raise
