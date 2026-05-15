
from sqlalchemy.orm import Session
from datetime import date, datetime
from database.session import SessionLocal, engine
from database.models import (
    Base, User, Student, College, Major, Thesis, ResearchAchievement,
    DegreeApplication, UserRole, ThesisStatus, DegreeApplicationStatus
)
from core.security import get_password_hash


def init_test_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        print("开始初始化测试数据...")
        
        admin_user = db.query(User).filter(User.username == "admin").first()
        if not admin_user:
            admin_user = User(
                username="admin",
                email="admin@example.com",
                phone="13800138000",
                role=UserRole.ADMIN,
                password_hash=get_password_hash("admin123"),
                is_active=True
            )
            db.add(admin_user)
            db.commit()
            print("创建管理员用户: admin/admin123")
        
        college_admin = db.query(User).filter(User.username == "college_admin").first()
        if not college_admin:
            college_admin = User(
                username="college_admin",
                email="college@example.com",
                phone="13800138001",
                role=UserRole.COLLEGE_ADMIN,
                password_hash=get_password_hash("admin123"),
                is_active=True
            )
            db.add(college_admin)
            db.commit()
            print("创建学院管理员用户: college_admin/admin123")
        
        college1 = db.query(College).filter(College.college_code == "CS001").first()
        if not college1:
            college1 = College(
                college_code="CS001",
                college_name="计算机学院",
                college_name_en="School of Computer Science",
                contact_person="张老师",
                contact_phone="010-12345678"
            )
            db.add(college1)
        
        college2 = db.query(College).filter(College.college_code == "EE001").first()
        if not college2:
            college2 = College(
                college_code="EE001",
                college_name="电子工程学院",
                college_name_en="School of Electronic Engineering",
                contact_person="李老师",
                contact_phone="010-12345679"
            )
            db.add(college2)
        db.commit()
        print("创建学院数据完成")
        
        major1 = db.query(Major).filter(Major.major_code == "CS00101").first()
        if not major1:
            major1 = Major(
                major_code="CS00101",
                major_name="计算机科学与技术",
                college_id=college1.id,
                degree_type="硕士"
            )
            db.add(major1)
        
        major2 = db.query(Major).filter(Major.major_code == "CS00102").first()
        if not major2:
            major2 = Major(
                major_code="CS00102",
                major_name="软件工程",
                college_id=college1.id,
                degree_type="硕士"
            )
            db.add(major2)
        db.commit()
        print("创建专业数据完成")
        
        students_data = [
            {"student_id": "2024001", "name": "张三", "gender": "男", "username": "zhangsan"},
            {"student_id": "2024002", "name": "李四", "gender": "女", "username": "lisi"},
            {"student_id": "2024003", "name": "王五", "gender": "男", "username": "wangwu"},
            {"student_id": "2024004", "name": "赵六", "gender": "女", "username": "zhaoliu"},
            {"student_id": "2024005", "name": "孙七", "gender": "男", "username": "sunqi"},
        ]
        
        for s_data in students_data:
            student = db.query(Student).filter(Student.student_id == s_data["student_id"]).first()
            if not student:
                user = db.query(User).filter(User.username == s_data["username"]).first()
                if not user:
                    user = User(
                        username=s_data["username"],
                        role=UserRole.STUDENT,
                        password_hash=get_password_hash("123456"),
                        is_active=True
                    )
                    db.add(user)
                    db.commit()
                
                student = Student(
                    user_id=user.id,
                    student_id=s_data["student_id"],
                    name=s_data["name"],
                    gender=s_data["gender"],
                    birth_date=date(2000, 1, 1),
                    id_card=f"11010120000101000{s_data['student_id'][-1]}",
                    college_id=college1.id,
                    major_id=major1.id,
                    student_type="全日制硕士",
                    enrollment_date=date(2024, 9, 1),
                    expected_graduation_date=date(2027, 6, 30),
                    supervisor="王教授",
                    is_degree_awarded=False,
                    is_graduated=False
                )
                db.add(student)
                db.commit()
                
                thesis = Thesis(
                    student_id=student.id,
                    title=f"{s_data['name']}的学位论文研究",
                    title_en=f"Research on {s_data['name']}'s Thesis",
                    abstract="本文主要研究了人工智能在各个领域的应用，包括计算机视觉、自然语言处理等方向。通过大量的实验验证了所提出方法的有效性。",
                    keywords="人工智能,机器学习,深度学习",
                    status=ThesisStatus.DRAFT
                )
                db.add(thesis)
                db.commit()
                
                print(f"创建学生: {s_data['student_id']} {s_data['name']} ({s_data['username']}/123456)")
        
        students = db.query(Student).all()
        achievement_types = ["论文发表", "专利申请", "获奖成果", "学术会议"]
        achievement_titles = [
            "基于深度学习的图像识别研究",
            "一种新型数据处理方法",
            "国家级研究生奖学金",
            "人工智能国际学术会议"
        ]
        
        for i, student in enumerate(students):
            for j in range(2):
                achievement = ResearchAchievement(
                    student_id=student.id,
                    achievement_type=achievement_types[j],
                    title=achievement_titles[j],
                    authors=student.name,
                    publication_date=date(2024, 6, 1 + j),
                    publication_name="计算机学报" if j == 0 else "电子学报",
                    is_core_journal=True if j == 0 else False,
                    status="pending"
                )
                db.add(achievement)
        db.commit()
        print("创建科研成果数据完成")
        
        for i, student in enumerate(students[:3]):
            application = DegreeApplication(
                student_id=student.id,
                degree_type="硕士",
                status=DegreeApplicationStatus.DRAFT
            )
            db.add(application)
        db.commit()
        print("创建学位申请数据完成")
        
        print("\n测试数据初始化完成！")
        print("\n登录账号:")
        print("  管理员: admin / admin123")
        print("  学院管理员: college_admin / admin123")
        print("  学生: zhangsan / 123456")
        print("        lisi / 123456")
        print("        wangwu / 123456")
        
    except Exception as e:
        print(f"初始化数据出错: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_test_data()
