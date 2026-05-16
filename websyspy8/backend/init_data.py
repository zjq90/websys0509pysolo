import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.auth import get_password_hash
from datetime import datetime, date

models.Base.metadata.create_all(bind=engine)


def init_data():
    db = SessionLocal()
    try:
        admin_user = db.query(models.User).filter(models.User.username == "admin").first()
        if not admin_user:
            admin_user = models.User(
                username="admin",
                password_hash=get_password_hash("admin123"),
                real_name="系统管理员",
                email="admin@example.com",
                phone="13800138000",
                role="admin",
                department="研究生院"
            )
            db.add(admin_user)
            print("Created admin user")

        student_user = db.query(models.User).filter(models.User.username == "student1").first()
        if not student_user:
            student_user = models.User(
                username="student1",
                password_hash=get_password_hash("student123"),
                real_name="张三",
                email="zhangsan@example.com",
                phone="13800138001",
                role="student",
                department="计算机学院"
            )
            db.add(student_user)
            print("Created student user")

        student2_user = db.query(models.User).filter(models.User.username == "student2").first()
        if not student2_user:
            student2_user = models.User(
                username="student2",
                password_hash=get_password_hash("student123"),
                real_name="李四",
                email="lisi@example.com",
                phone="13800138002",
                role="student",
                department="计算机学院"
            )
            db.add(student2_user)
            print("Created student2 user")
        db.flush()

        student1 = db.query(models.Student).filter(models.Student.student_id == "2023001").first()
        if not student1:
            student1 = models.Student(
                student_id="2023001",
                name="张三",
                gender="男",
                birth_date=date(1999, 1, 1),
                user_id=student_user.id if student_user else None,
                department="计算机学院",
                major="计算机科学与技术",
                grade="2023",
                education_type="硕士",
                study_length=3,
                enrollment_date=date(2023, 9, 1),
                expected_graduation_date=date(2026, 6, 30),
                tutor="王教授",
                email="zhangsan@example.com",
                phone="13800138001",
                status="在读"
            )
            db.add(student1)
            print("Created student1")

        student2 = db.query(models.Student).filter(models.Student.student_id == "2023002").first()
        if not student2:
            student2 = models.Student(
                student_id="2023002",
                name="李四",
                gender="男",
                birth_date=date(1999, 2, 1),
                user_id=student2_user.id if student2_user else None,
                department="计算机学院",
                major="软件工程",
                grade="2023",
                education_type="硕士",
                study_length=3,
                enrollment_date=date(2023, 9, 1),
                expected_graduation_date=date(2026, 6, 30),
                tutor="李教授",
                email="lisi@example.com",
                phone="13800138002",
                status="在读"
            )
            db.add(student2)
            print("Created student2")

        student3 = db.query(models.Student).filter(models.Student.student_id == "2022001").first()
        if not student3:
            student3 = models.Student(
                student_id="2022001",
                name="王五",
                gender="女",
                department="信息工程学院",
                major="通信工程",
                grade="2022",
                education_type="博士",
                study_length=4,
                status="在读"
            )
            db.add(student3)
            print("Created student3")
        db.flush()

        warning_item1 = db.query(models.WarningItem).filter(models.WarningItem.name == "学业成绩预警").first()
        if not warning_item1:
            warning_item1 = models.WarningItem(
                name="学业成绩预警",
                description="学生课程成绩不及格预警",
                category="成绩",
                message_template="同学{student_name}，您有课程成绩不及格，请及时关注并参加补考。",
                send_count_limit=2,
                is_enabled=True,
                applicable_departments="计算机学院,信息工程学院",
                applicable_grades="2022,2023",
                created_by=admin_user.id if admin_user else None
            )
            db.add(warning_item1)
            print("Created warning item 1")

        warning_item2 = db.query(models.WarningItem).filter(models.WarningItem.name == "学习进度预警").first()
        if not warning_item2:
            warning_item2 = models.WarningItem(
                name="学习进度预警",
                description="学生学习进度滞后预警",
                category="进度",
                message_template="同学{student_name}，您的培养计划进度滞后，请加快进度完成各项要求。",
                send_count_limit=3,
                is_enabled=True,
                applicable_departments="计算机学院,信息工程学院",
                applicable_grades="2022,2023",
                created_by=admin_user.id if admin_user else None
            )
            db.add(warning_item2)
            print("Created warning item 2")

        warning_item3 = db.query(models.WarningItem).filter(models.WarningItem.name == "论文答辩预警").first()
        if not warning_item3:
            warning_item3 = models.WarningItem(
                name="论文答辩预警",
                description="毕业论文进度提醒",
                category="论文",
                message_template="同学{student_name}，距离论文答辩还有一段时间，请抓紧完成论文写作。",
                send_count_limit=2,
                is_enabled=True,
                applicable_departments="计算机学院,信息工程学院",
                applicable_grades="2022",
                created_by=admin_user.id if admin_user else None
            )
            db.add(warning_item3)
            print("Created warning item 3")
        db.flush()

        content_setting = db.query(models.WarningContentSetting).filter(
            models.WarningContentSetting.setting_key == "default"
        ).first()
        if not content_setting:
            content_setting = models.WarningContentSetting(
                setting_key="default",
                setting_name="默认预警配置",
                description="系统默认的预警内容配置",
                is_auto_feedback_progress=True,
                is_auto_remind_graduation=True,
                is_auto_remind_thesis=True,
                is_auto_remind_training_plan=True,
                is_auto_check_training_plan=True,
                is_auto_check_courses=True,
                is_auto_check_study_period=True,
                remind_days_before=30,
                check_frequency="weekly",
                is_enabled=True,
                updated_by=admin_user.id if admin_user else None
            )
            db.add(content_setting)
            print("Created content setting")

        warning_record1 = db.query(models.WarningRecord).filter(
            models.WarningRecord.warning_item_id == warning_item1.id if warning_item1 else None,
            models.WarningRecord.student_id == student1.id if student1 else None
        ).first()
        if not warning_record1 and warning_item1 and student1:
            warning_record1 = models.WarningRecord(
                warning_item_id=warning_item1.id,
                student_id=student1.id,
                title="学业成绩预警",
                content="同学张三，您有课程成绩不及格，请及时关注并参加补考。",
                category="成绩",
                send_method="system",
                send_time=datetime.now(),
                is_read=False,
                send_count=1,
                status="待处理"
            )
            db.add(warning_record1)
            print("Created warning record 1")

        warning_record2 = db.query(models.WarningRecord).filter(
            models.WarningRecord.warning_item_id == warning_item2.id if warning_item2 else None,
            models.WarningRecord.student_id == student2.id if student2 else None
        ).first()
        if not warning_record2 and warning_item2 and student2:
            warning_record2 = models.WarningRecord(
                warning_item_id=warning_item2.id,
                student_id=student2.id,
                title="学习进度预警",
                content="同学李四，您的培养计划进度滞后，请加快进度完成各项要求。",
                category="进度",
                send_method="system",
                send_time=datetime.now(),
                is_read=True,
                read_time=datetime.now(),
                send_count=1,
                status="待处理"
            )
            db.add(warning_record2)
            print("Created warning record 2")

        db.commit()
        print("Data initialization completed successfully!")
        print("\nDefault accounts:")
        print("Admin: username=admin, password=admin123")
        print("Student1: username=student1, password=student123")
        print("Student2: username=student2, password=student123")

    except Exception as e:
        db.rollback()
        print(f"Error during initialization: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_data()
