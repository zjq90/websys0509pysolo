from sqlalchemy.orm import Session
import hashlib
from passlib.context import CryptContext
from app.db.database import SessionLocal, engine
from app.models.models import Base, User, Department, Major, Tutor, Student, AdmissionPlan, Notice, FAQ, ExamSubject
from datetime import datetime, date

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def _process_password(password: str) -> str:
    if len(password.encode('utf-8')) > 72:
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    return password

def get_password_hash(password: str) -> str:
    processed_password = _process_password(password)
    return pwd_context.hash(processed_password)

def init_test_data():
    print("正在创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成！")
    
    db = SessionLocal()
    
    try:
        if db.query(User).filter(User.username == "admin").first():
            print("测试数据已存在，跳过初始化")
            return
        
        print("开始初始化测试数据...")
        
        dept1 = Department(name="计算机科学与技术学院", code="CS", description="计算机科学与技术学院是学校重点学院")
        dept2 = Department(name="电子信息工程学院", code="EE", description="电子信息工程学院专注于电子与通信领域")
        dept3 = Department(name="数学与统计学院", code="MATH", description="数学与统计学院")
        db.add_all([dept1, dept2, dept3])
        db.flush()
        
        major1 = Major(department_id=dept1.id, name="计算机科学与技术", code="CS001", degree_type="master", description="计算机科学与技术硕士专业", enrollment_quota=50)
        major2 = Major(department_id=dept1.id, name="软件工程", code="CS002", degree_type="master", description="软件工程硕士专业", enrollment_quota=40)
        major3 = Major(department_id=dept1.id, name="人工智能", code="CS003", degree_type="doctor", description="人工智能博士专业", enrollment_quota=20)
        major4 = Major(department_id=dept2.id, name="电子与通信工程", code="EE001", degree_type="master", description="电子与通信工程硕士专业", enrollment_quota=35)
        db.add_all([major1, major2, major3, major4])
        db.flush()
        
        admin_user = User(
            username="admin",
            password=get_password_hash("admin123"),
            real_name="系统管理员",
            email="admin@example.com",
            phone="13800138000",
            role="admin",
            is_active=True
        )
        db.add(admin_user)
        db.flush()
        
        tutor1_user = User(
            username="tutor1",
            password=get_password_hash("tutor123"),
            real_name="张教授",
            email="zhang@example.com",
            phone="13800138001",
            role="tutor",
            department_id=dept1.id,
            is_active=True
        )
        tutor2_user = User(
            username="tutor2",
            password=get_password_hash("tutor123"),
            real_name="李教授",
            email="li@example.com",
            phone="13800138002",
            role="tutor",
            department_id=dept1.id,
            is_active=True
        )
        db.add_all([tutor1_user, tutor2_user])
        db.flush()
        
        tutor1 = Tutor(
            user_id=tutor1_user.id,
            major_id=major1.id,
            title="教授",
            research_fields="人工智能、机器学习",
            achievements="发表SCI论文20篇，主持国家级项目3项",
            contact_info="zhang@example.com",
            is_active=True
        )
        tutor2 = Tutor(
            user_id=tutor2_user.id,
            major_id=major2.id,
            title="副教授",
            research_fields="软件工程、分布式系统",
            achievements="发表论文15篇，获得省部级奖励2项",
            contact_info="li@example.com",
            is_active=True
        )
        db.add_all([tutor1, tutor2])
        db.flush()
        
        student1_user = User(
            username="student1",
            password=get_password_hash("student123"),
            real_name="王小明",
            email="wang@example.com",
            phone="13800138003",
            role="student",
            is_active=True
        )
        student2_user = User(
            username="student2",
            password=get_password_hash("student123"),
            real_name="李小红",
            email="lihong@example.com",
            phone="13800138004",
            role="student",
            is_active=True
        )
        db.add_all([student1_user, student2_user])
        db.flush()
        
        student1 = Student(
            user_id=student1_user.id,
            id_card="110101199901010001",
            student_number="2024001",
            gender="男",
            birth_date=date(1999, 1, 1),
            ethnicity="汉族",
            political_status="共青团员",
            undergraduate_school="XX大学",
            undergraduate_major="计算机科学与技术",
            address="北京市海淀区"
        )
        student2 = Student(
            user_id=student2_user.id,
            id_card="110101199902020002",
            student_number="2024002",
            gender="女",
            birth_date=date(1999, 2, 2),
            ethnicity="汉族",
            political_status="中共党员",
            undergraduate_school="YY大学",
            undergraduate_major="软件工程",
            address="上海市浦东新区"
        )
        db.add_all([student1, student2])
        db.flush()
        
        plan1 = AdmissionPlan(
            year=2024,
            major_id=major1.id,
            degree_type="master",
            admission_type="unified",
            plan_quota=30,
            exam_subjects="政治、英语、数学一、计算机专业基础",
            requirements="本科为计算机相关专业",
            is_published=True
        )
        plan2 = AdmissionPlan(
            year=2024,
            major_id=major2.id,
            degree_type="master",
            admission_type="unified",
            plan_quota=25,
            exam_subjects="政治、英语、数学二、软件工程基础",
            requirements="欢迎跨专业报考",
            is_published=True
        )
        plan3 = AdmissionPlan(
            year=2024,
            major_id=major3.id,
            degree_type="doctor",
            admission_type="recommend",
            plan_quota=10,
            exam_subjects="面试为主",
            requirements="推免生报考",
            is_published=True
        )
        db.add_all([plan1, plan2, plan3])
        db.flush()
        
        notice1 = Notice(
            title="2024年硕士研究生招生简章",
            content="欢迎报考我校2024年硕士研究生。报名时间：2023年10月5日至10月25日。考试时间：2023年12月23日至24日。",
            notice_type="admission",
            publisher_id=admin_user.id,
            is_published=True,
            view_count=100
        )
        notice2 = Notice(
            title="初试成绩查询通知",
            content="2024年硕士研究生招生考试初试成绩将于2月26日公布，考生可登录系统查询。",
            notice_type="exam",
            publisher_id=admin_user.id,
            is_published=True,
            view_count=200
        )
        notice3 = Notice(
            title="复试安排通知",
            content="复试时间定于3月20日-3月25日，具体安排请关注各学院通知。",
            notice_type="exam",
            publisher_id=admin_user.id,
            is_published=True
        )
        db.add_all([notice1, notice2, notice3])
        db.flush()
        
        faq1 = FAQ(
            student_id=student1.id,
            question="请问计算机专业接受跨专业报考吗？",
            answer="欢迎跨专业报考，但需要加试2门本科核心课程。",
            answerer_id=admin_user.id,
            question_time=datetime.now(),
            answer_time=datetime.now(),
            status="answered",
            is_public=True
        )
        faq2 = FAQ(
            student_id=student2.id,
            question="奖学金覆盖率是多少？",
            answer="硕士研究生奖学金覆盖率约80%，具体以当年政策为准。",
            answerer_id=admin_user.id,
            question_time=datetime.now(),
            answer_time=datetime.now(),
            status="answered",
            is_public=True
        )
        db.add_all([faq1, faq2])
        db.flush()
        
        subject1 = ExamSubject(
            subject_code="408",
            subject_name="计算机学科专业基础综合",
            major_id=major1.id,
            is_self_proposed=False,
            full_score=150,
            description="全国统一命题",
            syllabus="数据结构、计算机组成原理、操作系统、计算机网络",
            reference_books="《数据结构》严蔚敏、《计算机组成原理》唐朔飞等"
        )
        subject2 = ExamSubject(
            subject_code="801",
            subject_name="软件工程基础",
            major_id=major2.id,
            is_self_proposed=True,
            full_score=150,
            description="自命题科目",
            syllabus="软件工程概论、需求分析、软件设计、软件测试等",
            reference_books="《软件工程》张海藩等"
        )
        db.add_all([subject1, subject2])
        
        db.commit()
        print("测试数据初始化完成！")
        print("=" * 50)
        print("管理员账号：admin / admin123")
        print("导师账号：tutor1 / tutor123")
        print("学生账号：student1 / student123")
        print("=" * 50)
        
    except Exception as e:
        db.rollback()
        print(f"初始化失败：{e}")
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_test_data()
