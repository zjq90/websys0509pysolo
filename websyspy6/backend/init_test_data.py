from sqlalchemy.orm import Session
from datetime import date, datetime
from passlib.context import CryptContext

from database.database import SessionLocal
from database.models import (
    User, Student, Admin,
    ScholarshipType, ScholarshipApplication,
    StipendType, StipendApplication,
    AssistantPosition, AssistantApplication,
    LoanConfig, LoanApplication,
    LeaveApplication
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    truncated_password = password[:72]
    return pwd_context.hash(truncated_password)


def init_test_data():
    db = SessionLocal()
    
    try:
        print("开始初始化测试数据...")
        
        admin_user = User(
            username="admin",
            password=get_password_hash("admin123"),
            role="admin",
            created_at=datetime.now()
        )
        db.add(admin_user)
        db.flush()
        
        admin = Admin(
            user_id=admin_user.id,
            name="系统管理员",
            department="研究生院",
            phone="13800138000",
            email="admin@graduate.edu"
        )
        db.add(admin)
        db.flush()
        
        student_users = []
        students = []
        student_names = ["张三", "李四", "王五", "赵六", "钱七"]
        departments = ["计算机学院", "机械学院", "电信学院", "经管学院", "文学院"]
        majors = ["计算机科学", "机械工程", "通信工程", "工商管理", "汉语言文学"]
        political_statuses = ["群众", "共青团员", "中共预备党员", "中共党员"]
        
        for i in range(5):
            user = User(
                username=f"student{i+1}",
                password=get_password_hash("student123"),
                role="student",
                created_at=datetime.now()
            )
            db.add(user)
            db.flush()
            student_users.append(user)
            
            student = Student(
                user_id=user.id,
                student_id=f"202400{i+1}",
                name=student_names[i],
                gender="男" if i % 2 == 0 else "女",
                birth_date=date(2000 + i, 1 + i, 10 + i),
                department=departments[i],
                major=majors[i],
                grade="2024级",
                class_name=f"{majors[i]}1班",
                phone=f"1380013800{i+1}",
                email=f"student{i+1}@graduate.edu",
                political_status=political_statuses[i % len(political_statuses)]
            )
            db.add(student)
            students.append(student)
        
        db.flush()
        
        scholarship_types = [
            {"name": "国家奖学金", "category": "国家级", "amount": 20000, "description": "奖励特别优秀的研究生", "criteria": "GPA 3.8以上，科研成果突出"},
            {"name": "学业奖学金", "category": "校级", "amount": 10000, "description": "奖励学业优秀的研究生", "criteria": "GPA 3.5以上"},
            {"name": "社会奖学金", "category": "社会捐助", "amount": 5000, "description": "企业或个人捐助的奖学金", "criteria": "品学兼优"},
        ]
        
        for st in scholarship_types:
            db_type = ScholarshipType(**st, is_active=True)
            db.add(db_type)
        
        stipend_types = [
            {"name": "国家助学金", "category": "国家级", "amount": 6000, "description": "资助家庭经济困难学生", "criteria": "家庭经济困难证明"},
            {"name": "学校助学金", "category": "校级", "amount": 3000, "description": "学校设立的助学金", "criteria": "家庭经济困难"},
        ]
        
        for st in stipend_types:
            db_type = StipendType(**st, is_active=True)
            db.add(db_type)
        
        db.flush()
        
        position_types = ["助管", "兼职辅导员", "助研"]
        position_titles = [
            "学院办公室助理", "图书馆助理", "学生工作处助理",
            "班级辅导员助理", "年级辅导员助理",
            "实验室研究助理", "课题组研究助理", "科研项目助理"
        ]
        
        for i in range(6):
            pos_type = position_types[i // 2]
            position = AssistantPosition(
                position_type=pos_type,
                title=position_titles[i],
                department=departments[i % 5],
                description=f"{pos_type}岗位，协助处理日常事务",
                requirements="工作认真负责，熟悉办公软件",
                salary=800 + i * 100,
                max_applicants=3,
                is_active=True,
                creator_id=admin.id
            )
            db.add(position)
        
        db.flush()
        
        loan_config = LoanConfig(
            year="2024",
            application_start=date(2024, 9, 1),
            application_end=date(2024, 10, 31),
            max_amount=12000,
            description="2024年度国家助学贷款",
            is_active=True,
            creator_id=admin.id
        )
        db.add(loan_config)
        db.flush()
        
        leave_types = ["事假", "病假", "年假", "婚假", "其他"]
        for i in range(3):
            leave = LeaveApplication(
                student_id=students[i].id,
                leave_type=leave_types[i],
                start_date=date(2024, 11, 10 + i),
                end_date=date(2024, 11, 12 + i),
                days=2,
                reason=f"个人{leave_types[i]}申请",
                status="待审核" if i == 0 else "已通过"
            )
            db.add(leave)
        
        db.commit()
        print("测试数据初始化完成！")
        print("\n登录账号：")
        print("管理员账号: admin / admin123")
        print("学生账号: student1-student5 / student123")
        
    except Exception as e:
        print(f"初始化失败: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_test_data()
