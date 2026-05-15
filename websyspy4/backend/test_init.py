import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal, engine, Base
from app import models, auth
from datetime import datetime, date, timedelta

print("正在创建数据库表...")
Base.metadata.create_all(bind=engine)
print("数据库表创建完成！")

db = SessionLocal()
try:
    # 检查是否已有数据
    existing_user = db.query(models.User).filter(models.User.username == "admin").first()
    if existing_user:
        print("数据已存在，跳过初始化")
        sys.exit(0)

    print("开始初始化测试数据...")

    hashed_password = auth.get_password_hash("123456")

    # 创建管理员
    admin_user = models.User(
        username="admin",
        password_hash=hashed_password,
        email="admin@example.com",
        phone="13800000000",
        role="admin",
        real_name="系统管理员",
        status="active"
    )
    db.add(admin_user)
    db.flush()

    # 创建院系
    dept1 = models.Department(code="CS", name="计算机学院", description="计算机科学与技术学院")
    dept2 = models.Department(code="EE", name="电子工程学院", description="电子工程学院")
    db.add_all([dept1, dept2])
    db.flush()

    # 创建导师用户
    supervisor_users = []
    for i in range(1, 3):
        su_user = models.User(
            username=f"supervisor{i}",
            password_hash=hashed_password,
            email=f"supervisor{i}@example.com",
            phone=f"1380000000{i}",
            role="supervisor",
            real_name=f"导师{i:02d}",
            status="active"
        )
        supervisor_users.append(su_user)
    db.add_all(supervisor_users)
    db.flush()

    # 创建导师档案
    for i, su_user in enumerate(supervisor_users):
        supervisor = models.Supervisor(
            user_id=su_user.id,
            department_id=dept1.id,
            employee_id=f"T2024{i:03d}",
            title="教授" if i == 0 else "副教授",
            research_direction="人工智能、机器学习",
            education_background="博士研究生",
            work_experience="10年教学经验",
            achievements="发表论文50余篇",
            max_students=5,
            current_students=0,
            is_selected=True,
            is_showcase=i == 0
        )
        db.add(supervisor)

    # 创建学生用户
    student_users = []
    for i in range(1, 4):
        st_user = models.User(
            username=f"student{i}",
            password_hash=hashed_password,
            email=f"student{i}@example.com",
            phone=f"1390000000{i}",
            role="student",
            real_name=f"学生{i:02d}",
            status="active"
        )
        student_users.append(st_user)
    db.add_all(student_users)
    db.flush()

    # 创建学生档案
    for i, st_user in enumerate(student_users):
        student = models.Student(
            user_id=st_user.id,
            department_id=dept1.id,
            student_id=f"S2024{i:03d}",
            grade="2024",
            major="计算机科学与技术",
            research_interest="机器学习、深度学习",
            enrollment_date=date(2024, 9, 1),
            is_selected=True
        )
        db.add(student)

    db.commit()
    print("测试数据初始化完成！")
    print("\n测试账号：")
    print("管理员：admin / 123456")
    print("导师：supervisor1 / 123456")
    print("导师：supervisor2 / 123456")
    print("学生：student1 / 123456")
    print("学生：student2 / 123456")
    print("学生：student3 / 123456")

except Exception as e:
    db.rollback()
    print(f"初始化失败: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
