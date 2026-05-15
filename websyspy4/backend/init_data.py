import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app import models, auth
from datetime import date


def init_data():
    # 先创建所有表
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        if db.query(models.User).filter(models.User.username == "admin").first():
            print("数据已存在，跳过初始化")
            return

        print("开始初始化数据...")

        hashed_password = auth.get_password_hash("123456")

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

        dept1 = models.Department(code="CS", name="计算机学院", description="计算机科学与技术学院")
        dept2 = models.Department(code="EE", name="电子工程学院", description="电子工程学院")
        dept3 = models.Department(code="ME", name="机械工程学院", description="机械工程学院")
        db.add_all([dept1, dept2, dept3])
        db.flush()

        supervisor_users = []
        supervisors = []
        for i in range(1, 6):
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

        for i, su_user in enumerate(supervisor_users):
            supervisor = models.Supervisor(
                user_id=su_user.id,
                department_id=dept1.id if i < 3 else dept2.id,
                employee_id=f"T2024{i:03d}",
                title="教授" if i < 2 else "副教授",
                research_direction="人工智能、机器学习" if i < 2 else "软件工程、大数据",
                education_background="博士研究生",
                work_experience="10年教学经验",
                achievements="发表论文50余篇",
                max_students=5,
                current_students=0,
                is_selected=True,
                is_showcase=i < 3
            )
            supervisors.append(supervisor)
        db.add_all(supervisors)
        db.flush()

        student_users = []
        students = []
        for i in range(1, 11):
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

        for i, st_user in enumerate(student_users):
            student = models.Student(
                user_id=st_user.id,
                department_id=dept1.id if i < 5 else dept2.id,
                student_id=f"S2024{i:03d}",
                grade="2024",
                major="计算机科学与技术" if i < 5 else "电子信息工程",
                research_interest="机器学习、深度学习",
                enrollment_date=date(2024, 9, 1),
                is_selected=True
            )
            students.append(student)
        db.add_all(students)
        db.flush()

        schedule = models.SelectionSchedule(
            name="2024级研究生导师互选",
            academic_year="2024",
            start_time=datetime.now() - timedelta(days=1),
            end_time=datetime.now() + timedelta(days=30),
            status="active",
            description="2024级研究生导师双向选择",
            created_by=admin_user.id
        )
        db.add(schedule)
        db.flush()

        for i in range(3):
            selection = models.Selection(
                schedule_id=schedule.id,
                student_id=students[i].id,
                supervisor_id=supervisors[0].id,
                priority=1,
                student_status="approved",
                supervisor_status="approved",
                department_status="approved",
                graduate_school_status="approved",
                final_status="approved"
            )
            db.add(selection)
        db.flush()

        for i in range(3):
            supervision = models.Supervision(
                student_id=students[i].id,
                supervisor_id=supervisors[0].id,
                start_date=date(2024, 10, 1),
                status="active",
                supervision_type="硕士导师"
            )
            db.add(supervision)

        training = models.SupervisorTraining(
            supervisor_id=supervisors[0].id,
            training_name="研究生导师培训",
            training_date=date(2024, 1, 15),
            training_content="导师职责、培养规范",
            training_hours=16.0,
            status="completed"
        )
        db.add(training)

        evaluation = models.SupervisorEvaluation(
            supervisor_id=supervisors[0].id,
            evaluator_id=admin_user.id,
            evaluation_year="2024",
            teaching_score=90.0,
            research_score=88.0,
            ethics_score=95.0,
            overall_score=91.0,
            comments="表现优秀",
            status="finalized"
        )
        db.add(evaluation)

        defense = models.Defense(
            student_id=students[0].id,
            defense_type="thesis",
            thesis_title="基于深度学习的图像识别研究",
            thesis_abstract="本文研究了深度学习在图像识别领域的应用...",
            application_date=date(2024, 12, 1),
            defense_date=date(2025, 3, 15),
            defense_location="计算机学院会议室301",
            supervisor_opinion="同意答辩",
            supervisor_status="approved",
            department_status="pending",
            defense_result="pending",
            degree_awarded=False,
            status="pending"
        )
        db.add(defense)
        db.flush()

        committee1 = models.DefenseCommitteeMember(
            defense_id=defense.id,
            name="张教授",
            title="教授",
            affiliation="清华大学",
            is_chair=True,
            role="主席"
        )
        committee2 = models.DefenseCommitteeMember(
            defense_id=defense.id,
            name="李教授",
            title="副教授",
            affiliation="北京大学",
            is_chair=False,
            role="委员"
        )
        db.add_all([committee1, committee2])

        db.commit()
        print("数据初始化完成！")
        print("\n测试账号：")
        print("管理员：admin / 123456")
        print("导师：supervisor1-supervisor5 / 123456")
        print("学生：student1-student10 / 123456")

    except Exception as e:
        db.rollback()
        print(f"初始化失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_data()
