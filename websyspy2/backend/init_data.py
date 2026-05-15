from sqlalchemy.orm import Session
from database.database import SessionLocal, engine, Base
from database.models import User, Student, Enrollment, Payment, EducationRecord, Award, Paper
from utils.auth import get_password_hash
from datetime import datetime, date

def init_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        if db.query(User).count() > 0:
            print("数据已存在，跳过初始化")
            return
        
        admin = User(
            username="admin",
            password_hash=get_password_hash("admin123"),
            role="admin",
            name="系统管理员",
            email="admin@example.com",
            phone="13800000000"
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        
        student_user1 = User(
            username="2024001",
            password_hash=get_password_hash("123456"),
            role="student",
            name="张三",
            email="zhangsan@example.com",
            phone="13800000001"
        )
        db.add(student_user1)
        db.commit()
        db.refresh(student_user1)
        
        student1 = Student(
            user_id=student_user1.id,
            student_id="2024001",
            id_card="110101199901010001",
            name="张三",
            gender="男",
            birth_date=date(1999, 1, 1),
            ethnicity="汉族",
            political_status="中共党员",
            native_place="北京市",
            address="北京市海淀区",
            enrollment_date=date(2024, 9, 1),
            grade="2024",
            college="计算机学院",
            major="计算机科学与技术",
            student_type="硕士",
            study_mode="全日制",
            tutor="李教授",
            class_name="计硕2401班",
            status="在读",
            is_registered=True,
            is_paid=True,
            arrears_amount=0.0
        )
        db.add(student1)
        db.commit()
        db.refresh(student1)
        
        enrollment1 = Enrollment(
            student_id=student1.id,
            is_new_student=True,
            report_status="已报到",
            face_verified=True,
            info_verified=True,
            report_date=datetime.now()
        )
        db.add(enrollment1)
        
        student_user2 = User(
            username="2024002",
            password_hash=get_password_hash("123456"),
            role="student",
            name="李四",
            email="lisi@example.com",
            phone="13800000002"
        )
        db.add(student_user2)
        db.commit()
        db.refresh(student_user2)
        
        student2 = Student(
            user_id=student_user2.id,
            student_id="2024002",
            id_card="110101199902020002",
            name="李四",
            gender="女",
            birth_date=date(1999, 2, 2),
            ethnicity="汉族",
            political_status="共青团员",
            native_place="上海市",
            address="上海市浦东新区",
            enrollment_date=date(2024, 9, 1),
            grade="2024",
            college="计算机学院",
            major="软件工程",
            student_type="硕士",
            study_mode="全日制",
            tutor="王教授",
            class_name="计硕2401班",
            status="在读",
            is_registered=False,
            is_paid=False,
            arrears_amount=8000.0
        )
        db.add(student2)
        db.commit()
        db.refresh(student2)
        
        enrollment2 = Enrollment(
            student_id=student2.id,
            is_new_student=True,
            report_status="已报到",
            face_verified=True,
            info_verified=True,
            report_date=datetime.now()
        )
        db.add(enrollment2)
        
        student_user3 = User(
            username="2023001",
            password_hash=get_password_hash("123456"),
            role="student",
            name="王五",
            email="wangwu@example.com",
            phone="13800000003"
        )
        db.add(student_user3)
        db.commit()
        db.refresh(student_user3)
        
        student3 = Student(
            user_id=student_user3.id,
            student_id="2023001",
            id_card="110101199803030003",
            name="王五",
            gender="男",
            birth_date=date(1998, 3, 3),
            ethnicity="满族",
            political_status="群众",
            native_place="广东省",
            address="广州市天河区",
            enrollment_date=date(2023, 9, 1),
            grade="2023",
            college="信息工程学院",
            major="人工智能",
            student_type="博士",
            study_mode="全日制",
            tutor="赵教授",
            class_name="信博2301班",
            status="在读",
            is_registered=True,
            is_paid=True,
            arrears_amount=0.0
        )
        db.add(student3)
        db.commit()
        db.refresh(student3)
        
        payment1 = Payment(
            student_id=student1.id,
            payment_no="PAY202409010001",
            amount=8000.0,
            payment_type="学费",
            academic_year="2024-2025",
            payment_date=date(2024, 9, 1),
            status="已支付",
            source="手动录入"
        )
        db.add(payment1)
        
        payment2 = Payment(
            student_id=student3.id,
            payment_no="PAY202409010002",
            amount=10000.0,
            payment_type="学费",
            academic_year="2024-2025",
            payment_date=date(2024, 9, 1),
            status="已支付",
            source="手动录入"
        )
        db.add(payment2)
        
        education1 = EducationRecord(
            student_id=student1.id,
            education_type="本科",
            school="清华大学",
            major="计算机科学与技术",
            start_date=date(2020, 9, 1),
            end_date=date(2024, 6, 30),
            degree="学士",
            certificate_no="20240001"
        )
        db.add(education1)
        
        education2 = EducationRecord(
            student_id=student3.id,
            education_type="硕士",
            school="北京大学",
            major="软件工程",
            start_date=date(2020, 9, 1),
            end_date=date(2023, 6, 30),
            degree="硕士",
            certificate_no="20230001"
        )
        db.add(education2)
        
        award1 = Award(
            student_id=student1.id,
            award_name="国家奖学金",
            award_level="国家级",
            award_date=date(2024, 10, 15),
            awarding_org="教育部",
            certificate_no="2024GJ001"
        )
        db.add(award1)
        
        award2 = Award(
            student_id=student3.id,
            award_name="优秀研究生",
            award_level="校级",
            award_date=date(2024, 5, 20),
            awarding_org="学校研究生院",
            certificate_no="2024XJ001"
        )
        db.add(award2)
        
        paper1 = Paper(
            student_id=student3.id,
            paper_title="基于深度学习的图像识别研究",
            journal_name="计算机学报",
            publish_date=date(2024, 6, 15),
            paper_type="EI",
            author_order=1,
            corresponding_author=True
        )
        db.add(paper1)
        
        paper2 = Paper(
            student_id=student3.id,
            paper_title="自然语言处理技术进展",
            journal_name="中文信息学报",
            publish_date=date(2024, 8, 20),
            paper_type="核心期刊",
            author_order=2,
            corresponding_author=False
        )
        db.add(paper2)
        
        db.commit()
        
        print("数据初始化完成!")
        print("管理员账号: admin / admin123")
        print("学生账号: 2024001 / 123456 (张三)")
        print("学生账号: 2024002 / 123456 (李四 - 欠费状态)")
        print("学生账号: 2023001 / 123456 (王五 - 博士生)")
        
    except Exception as e:
        db.rollback()
        print(f"初始化失败: {e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_data()
