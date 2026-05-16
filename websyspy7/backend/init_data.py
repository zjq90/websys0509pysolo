import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from datetime import date
from app.database import SessionLocal, engine, Base
from app import models, auth


def init_test_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        admin_user = db.query(models.User).filter(models.User.username == "admin").first()
        if not admin_user:
            hashed_password = auth.get_password_hash("admin123")
            admin_user = models.User(
                username="admin",
                password_hash=hashed_password,
                real_name="系统管理员",
                email="admin@graduate.edu",
                phone="13800138000",
                role="admin"
            )
            db.add(admin_user)
            db.flush()
            
            admin = models.Admin(
                user_id=admin_user.id,
                admin_no="A001",
                department="研究生院",
                position="主任"
            )
            db.add(admin)
        
        disciplines_data = [
            {"code": "0812", "name": "计算机科学与技术", "type": "学术学科", "level": "一级学科", "is_key": True, "college": "计算机学院"},
            {"code": "0835", "name": "软件工程", "type": "学术学科", "level": "一级学科", "is_key": False, "college": "计算机学院"},
            {"code": "0854", "name": "电子信息", "type": "专业学位", "level": "专业学位类别", "is_key": False, "college": "信息学院"},
            {"code": "0802", "name": "机械工程", "type": "学术学科", "level": "一级学科", "is_key": True, "college": "机械学院"},
            {"code": "1201", "name": "管理科学与工程", "type": "学术学科", "level": "一级学科", "is_key": False, "college": "管理学院"},
        ]
        
        disciplines = []
        for disc_data in disciplines_data:
            disc = db.query(models.Discipline).filter(models.Discipline.code == disc_data["code"]).first()
            if not disc:
                disc = models.Discipline(**disc_data)
                db.add(disc)
                db.flush()
            disciplines.append(disc)
        
        students_data = [
            {"username": "student1", "real_name": "张三", "student_no": "2021001", "grade": "2021", "advisor": "李教授", "degree_type": "学术型"},
            {"username": "student2", "real_name": "李四", "student_no": "2021002", "grade": "2021", "advisor": "王教授", "degree_type": "专业型"},
            {"username": "student3", "real_name": "王五", "student_no": "2022001", "grade": "2022", "advisor": "赵教授", "degree_type": "学术型"},
            {"username": "student4", "real_name": "赵六", "student_no": "2022002", "grade": "2022", "advisor": "刘教授", "degree_type": "专业型"},
            {"username": "student5", "real_name": "孙七", "student_no": "2023001", "grade": "2023", "advisor": "陈教授", "degree_type": "学术型"},
        ]
        
        students = []
        for i, stud_data in enumerate(students_data):
            user = db.query(models.User).filter(models.User.username == stud_data["username"]).first()
            if not user:
                hashed_password = auth.get_password_hash("student123")
                user = models.User(
                    username=stud_data["username"],
                    password_hash=hashed_password,
                    real_name=stud_data["real_name"],
                    email=f"{stud_data['username']}@graduate.edu",
                    phone=f"138001380{i+1}",
                    role="student"
                )
                db.add(user)
                db.flush()
            
            student = db.query(models.Student).filter(models.Student.student_no == stud_data["student_no"]).first()
            if not student:
                student = models.Student(
                    user_id=user.id,
                    student_no=stud_data["student_no"],
                    discipline_id=disciplines[i % len(disciplines)].id,
                    enrollment_date=date(int(stud_data["grade"]), 9, 1),
                    grade=stud_data["grade"],
                    advisor=stud_data["advisor"],
                    status="在读",
                    degree_type=stud_data["degree_type"]
                )
                db.add(student)
                db.flush()
            students.append(student)
        
        theses_data = [
            {"title": "深度学习在图像识别中的应用研究", "abstract": "本文研究了深度学习算法在图像识别领域的应用...", "keywords": "深度学习,图像识别,神经网络"},
            {"title": "分布式系统一致性算法研究", "abstract": "本文研究了分布式系统中的一致性问题...", "keywords": "分布式系统,一致性算法,Paxos"},
            {"title": "基于大数据的用户行为分析", "abstract": "本文利用大数据技术对用户行为进行分析...", "keywords": "大数据,用户行为,数据分析"},
            {"title": "机器人路径规划算法优化", "abstract": "本文对机器人路径规划算法进行了优化...", "keywords": "机器人,路径规划,算法优化"},
        ]
        
        for i, thesis_data in enumerate(theses_data):
            thesis = db.query(models.Thesis).filter(models.Thesis.title == thesis_data["title"]).first()
            if not thesis:
                thesis = models.Thesis(
                    student_id=students[i].id,
                    discipline_id=students[i].discipline_id,
                    title=thesis_data["title"],
                    abstract=thesis_data["abstract"],
                    keywords=thesis_data["keywords"],
                    submission_date=date(2024, 3, 15),
                    status="待评审"
                )
                db.add(thesis)
                db.flush()
            
            reviews = db.query(models.ThesisReview).filter(models.ThesisReview.thesis_id == thesis.id).count()
            if reviews == 0:
                review1 = models.ThesisReview(
                    thesis_id=thesis.id,
                    reviewer_id=admin_user.id,
                    reviewer_name="系统管理员",
                    status="待评审"
                )
                review2 = models.ThesisReview(
                    thesis_id=thesis.id,
                    reviewer_id=admin_user.id,
                    reviewer_name="评审专家A",
                    score=85.0 if i % 2 == 0 else None,
                    comment="论文结构合理，实验数据充分" if i % 2 == 0 else None,
                    review_date=date(2024, 4, 1) if i % 2 == 0 else None,
                    status="已评审" if i % 2 == 0 else "待评审"
                )
                db.add(review1)
                db.add(review2)
        
        years = [2021, 2022, 2023, 2024]
        for year in years:
            for disc in disciplines:
                enrollment = db.query(models.Enrollment).filter(
                    models.Enrollment.year == year,
                    models.Enrollment.discipline_id == disc.id
                ).first()
                if not enrollment:
                    enrollment = models.Enrollment(
                        year=year,
                        discipline_id=disc.id,
                        plan_count=30 + year % 10,
                        actual_count=28 + year % 8,
                        admitted_count=25 + year % 6
                    )
                    db.add(enrollment)
        
        for i, student in enumerate(students[:2]):
            graduation = db.query(models.Graduation).filter(models.Graduation.student_id == student.id).first()
            if not graduation:
                graduation = models.Graduation(
                    student_id=student.id,
                    student_name=student.user.real_name,
                    student_no=student.student_no,
                    graduation_date=date(2024, 6, 30),
                    degree_date=date(2024, 6, 30),
                    degree_certificate_no=f"DX202400{i+1}",
                    graduation_certificate_no=f"BY202400{i+1}",
                    status="已毕业"
                )
                db.add(graduation)
        
        db.commit()
        print("测试数据初始化完成！")
        print("管理员账号: admin / admin123")
        print("学生账号: student1~student5 / student123")
        
    except Exception as e:
        db.rollback()
        print(f"初始化失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_test_data()
