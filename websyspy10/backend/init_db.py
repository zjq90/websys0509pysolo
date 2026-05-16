
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.models import User, Department, Student
from app.core.security import get_password_hash
from datetime import datetime

def init_db():
    print("开始初始化数据库...")
    
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        if db.query(Department).count() == 0:
            print("创建院系数据...")
            departments = [
                Department(name="计算机学院", code="CS"),
                Department(name="电子信息学院", code="EE"),
                Department(name="机械工程学院", code="ME"),
                Department(name="材料科学与工程学院", code="MSE"),
                Department(name="经济管理学院", code="EM"),
            ]
            db.add_all(departments)
            db.commit()
            for dept in departments:
                db.refresh(dept)
        
        if db.query(User).count() == 0:
            print("创建管理员用户...")
            cs_dept = db.query(Department).filter(Department.code == "CS").first()
            
            admin = User(
                username="admin",
                password_hash=get_password_hash("admin123"),
                real_name="系统管理员",
                employee_id="ADMIN001",
                department_id=cs_dept.id,
                role="admin",
                phone="13800138000",
                email="admin@example.com",
                is_active=True
            )
            db.add(admin)
            
            teacher = User(
                username="teacher",
                password_hash=get_password_hash("teacher123"),
                real_name="张老师",
                employee_id="TEA001",
                department_id=cs_dept.id,
                role="teacher",
                phone="13800138001",
                email="teacher@example.com",
                is_active=True
            )
            db.add(teacher)
            db.commit()
        
        if db.query(Student).count() == 0:
            print("创建测试学生数据...")
            departments = db.query(Department).all()
            dept_map = {dept.code: dept.id for dept in departments}
            
            student_types = ["硕士", "博士", "同等学力"]
            statuses = ["在读", "休学", "毕业"]
            
            import random
            
            for i in range(1, 101):
                dept_code = random.choice(list(dept_map.keys()))
                student = Student(
                    student_id=f"S{2024000 + i}",
                    name=f"学生{i}",
                    gender=random.choice(["男", "女"]),
                    birthday=datetime(1995 + i % 10, i % 12 + 1, i % 28 + 1),
                    id_card=f"110101{1995 + i % 10:04d}{i % 12 + 1:02d}{i % 28 + 1:02d}{i:04d}",
                    department_id=dept_map[dept_code],
                    major=random.choice(["计算机科学与技术", "软件工程", "人工智能", "数据科学"]),
                    student_type=random.choice(student_types),
                    enrollment_date=datetime(2024, 9, 1),
                    graduation_date=datetime(2027, 6, 30),
                    degree=random.choice(["工学硕士", "理学硕士", "工学博士"]),
                    education_level=random.choice(["硕士研究生", "博士研究生"]),
                    status=random.choice(statuses),
                    tutor=random.choice(["李教授", "王教授", "张教授", "刘教授"]),
                    phone=f"138{random.randint(1000000, 9999999)}",
                    email=f"student{i}@example.com",
                    address=f"北京市海淀区学院路{i}号",
                    political_status=random.choice(["中共党员", "共青团员", "群众"]),
                    nationality="中国",
                    native_place=random.choice(["北京", "上海", "广州", "深圳", "杭州", "南京"]),
                    marital_status=random.choice(["未婚", "已婚"]),
                    company="",
                    info_completed=random.choice([True, False]),
                )
                db.add(student)
                
                if i % 20 == 0:
                    db.commit()
            
            db.commit()
        
        print("数据库初始化完成！")
        print("管理员账号: admin / admin123")
        print("教师账号: teacher / teacher123")
        
    except Exception as e:
        print(f"初始化数据库失败: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
