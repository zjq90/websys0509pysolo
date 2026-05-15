import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from datetime import date
from passlib.context import CryptContext

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQLALCHEMY_DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'graduate_system.db')}"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Float, Date, Boolean
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20))
    role = Column(String(20), nullable=False)
    real_name = Column(String(50), nullable=False)
    avatar = Column(String(255))
    status = Column(String(20), default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Supervisor(Base):
    __tablename__ = "supervisors"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    employee_id = Column(String(50), unique=True, nullable=False)
    title = Column(String(50))
    research_direction = Column(String(255))
    education_background = Column(Text)
    work_experience = Column(Text)
    achievements = Column(Text)
    max_students = Column(Integer, default=5)
    current_students = Column(Integer, default=0)
    is_selected = Column(Boolean, default=True)
    is_showcase = Column(Boolean, default=False)
    selection_status = Column(String(20), default="approved")

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    student_id = Column(String(50), unique=True, nullable=False)
    grade = Column(String(20))
    major = Column(String(100))
    research_interest = Column(String(255))
    enrollment_date = Column(Date)
    is_selected = Column(Boolean, default=True)
    selection_status = Column(String(20), default="approved")


def main():
    print("正在创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成！")
    
    db = SessionLocal()
    try:
        existing_user = db.query(User).filter(User.username == "admin").first()
        if existing_user:
            print("数据已存在，跳过初始化！")
            return

        print("开始初始化测试数据...")
        
        hashed_password = pwd_context.hash("123456")

        admin_user = User(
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

        dept1 = Department(code="CS", name="计算机学院", description="计算机科学与技术学院")
        dept2 = Department(code="EE", name="电子工程学院", description="电子工程学院")
        db.add_all([dept1, dept2])
        db.flush()

        supervisor_users = []
        for i in range(1, 3):
            su_user = User(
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

        for i, su_user in enumerate(supervisor_users):
            supervisor = Supervisor(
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

        student_users = []
        for i in range(1, 4):
            st_user = User(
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

        for i, st_user in enumerate(student_users):
            student = Student(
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


if __name__ == "__main__":
    main()
