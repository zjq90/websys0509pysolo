import asyncio
from datetime import date
from database import SessionLocal, engine
from models import Base, User, Department, Teacher, Student, Course, TrainingProgram, TrainingProgramCourse, PersonalPlan, PersonalPlanCourse, Grade, Thesis, JointTrainingUnit, Evaluation
from security import get_password_hash


def init_database():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    try:
        if db.query(User).count() > 0:
            print("数据库已初始化，跳过数据创建")
            return
        
        print("开始创建测试数据...")
        
        # 创建院系
        dept1 = Department(code="CS", name="计算机学院", description="计算机科学与技术学院")
        dept2 = Department(code="EE", name="电子信息学院", description="电子与信息工程学院")
        dept3 = Department(code="ME", name="机械工程学院", description="机械工程学院")
        db.add_all([dept1, dept2, dept3])
        db.flush()
        
        # 创建管理员账号
        admin = User(
            username="admin",
            password_hash=get_password_hash("123456"),
            real_name="系统管理员",
            role="admin",
            email="admin@example.com",
            phone="13800000000"
        )
        db.add(admin)
        db.flush()
        
        # 创建导师账号
        teacher_user1 = User(
            username="teacher001",
            password_hash=get_password_hash("123456"),
            real_name="张教授",
            role="teacher",
            email="zhang@example.com",
            phone="13800000001"
        )
        teacher_user2 = User(
            username="teacher002",
            password_hash=get_password_hash("123456"),
            real_name="李教授",
            role="teacher",
            email="li@example.com",
            phone="13800000002"
        )
        db.add_all([teacher_user1, teacher_user2])
        db.flush()
        
        teacher1 = Teacher(
            user_id=teacher_user1.id,
            department_id=dept1.id,
            teacher_no="T001",
            title="教授",
            research_area="人工智能、机器学习"
        )
        teacher2 = Teacher(
            user_id=teacher_user2.id,
            department_id=dept2.id,
            teacher_no="T002",
            title="副教授",
            research_area="信号处理、通信技术"
        )
        db.add_all([teacher1, teacher2])
        db.flush()
        
        # 创建学生账号
        student_users = []
        for i in range(1, 6):
            user = User(
                username=f"student00{i}",
                password_hash=get_password_hash("123456"),
                real_name=f"学生{i}",
                role="student",
                email=f"student00{i}@example.com",
                phone=f"1380000010{i}"
            )
            student_users.append(user)
        db.add_all(student_users)
        db.flush()
        
        # 创建学生信息
        students = []
        majors = ["计算机科学与技术", "软件工程", "人工智能", "电子信息工程", "通信工程"]
        for i, user in enumerate(student_users):
            dept = dept1 if i < 3 else dept2
            student = Student(
                user_id=user.id,
                department_id=dept.id,
                student_no=f"S202400{i+1}",
                supervisor_id=teacher1.id if i < 3 else teacher2.id,
                grade="2024级",
                major=majors[i],
                research_direction=f"{majors[i]}方向研究",
                enrollment_date=date(2024, 9, 1),
                expected_graduation_date=date(2027, 6, 30),
                is_joint_training=(i == 4)
            )
            students.append(student)
        db.add_all(students)
        db.flush()
        
        # 创建课程
        courses = [
            Course(code="CS001", name="高等工程数学", credits=3.0, hours=48, course_type="required", description="研究生数学基础课程"),
            Course(code="CS002", name="机器学习", credits=3.0, hours=48, course_type="required", description="机器学习基础理论与算法"),
            Course(code="CS003", name="深度学习", credits=3.0, hours=48, course_type="elective", description="深度学习理论与实践"),
            Course(code="CS004", name="自然语言处理", credits=2.0, hours=32, course_type="elective", description="NLP基础与应用"),
            Course(code="CS005", name="计算机视觉", credits=2.0, hours=32, course_type="elective", description="CV基础与应用"),
            Course(code="EE001", name="信号与系统", credits=3.0, hours=48, course_type="required", description="信号处理基础"),
            Course(code="EE002", name="数字通信", credits=3.0, hours=48, course_type="required", description="数字通信原理"),
            Course(code="EE003", name="无线通信", credits=2.0, hours=32, course_type="elective", description="无线通信技术"),
        ]
        db.add_all(courses)
        db.flush()
        
        # 创建培养方案
        program1 = TrainingProgram(
            department_id=dept1.id,
            name="计算机科学与技术研究生培养方案",
            major="计算机科学与技术",
            grade="2024级",
            total_credits_required=32.0,
            description="计算机科学与技术专业硕士研究生培养方案"
        )
        program2 = TrainingProgram(
            department_id=dept2.id,
            name="电子信息工程研究生培养方案",
            major="电子信息工程",
            grade="2024级",
            total_credits_required=30.0,
            description="电子信息工程专业硕士研究生培养方案"
        )
        db.add_all([program1, program2])
        db.flush()
        
        # 为培养方案添加课程
        program_courses = [
            TrainingProgramCourse(training_program_id=program1.id, course_id=courses[0].id, course_type="公共基础课", is_required=True),
            TrainingProgramCourse(training_program_id=program1.id, course_id=courses[1].id, course_type="专业必修课", is_required=True),
            TrainingProgramCourse(training_program_id=program1.id, course_id=courses[2].id, course_type="专业选修课", is_required=False),
            TrainingProgramCourse(training_program_id=program1.id, course_id=courses[3].id, course_type="专业选修课", is_required=False),
            TrainingProgramCourse(training_program_id=program1.id, course_id=courses[4].id, course_type="专业选修课", is_required=False),
            TrainingProgramCourse(training_program_id=program2.id, course_id=courses[0].id, course_type="公共基础课", is_required=True),
            TrainingProgramCourse(training_program_id=program2.id, course_id=courses[5].id, course_type="专业必修课", is_required=True),
            TrainingProgramCourse(training_program_id=program2.id, course_id=courses[6].id, course_type="专业必修课", is_required=True),
            TrainingProgramCourse(training_program_id=program2.id, course_id=courses[7].id, course_type="专业选修课", is_required=False),
        ]
        db.add_all(program_courses)
        db.flush()
        
        # 为学生创建个人培养计划
        for i, student in enumerate(students):
            program = program1 if i < 3 else program2
            plan = PersonalPlan(
                student_id=student.id,
                training_program_id=program.id,
                status="draft" if i < 2 else "approved"
            )
            db.add(plan)
            db.flush()
            
            # 添加计划课程
            program_course_list = [pc for pc in program_courses if pc.training_program_id == program.id]
            for j, pc in enumerate(program_course_list[:3]):
                plan_course = PersonalPlanCourse(
                    personal_plan_id=plan.id,
                    course_id=pc.course_id,
                    semester=f"第{j+1}学期",
                    is_elective=not pc.is_required
                )
                db.add(plan_course)
        
        # 创建成绩
        grades = []
        semesters = ["2024秋季", "2025春季", "2024秋季"]
        for i, student in enumerate(students[:3]):
            for j, course in enumerate(courses[:3]):
                grade = Grade(
                    student_id=student.id,
                    course_id=course.id,
                    semester=semesters[j],
                    score=85 + i*2 - j*3,
                    status="published" if j < 2 else "confirmed",
                    is_from_joint_unit=student.is_joint_training
                )
                grades.append(grade)
        db.add_all(grades)
        
        # 创建论文记录
        theses = []
        thesis_titles = [
            "基于深度学习的图像识别研究",
            "自然语言处理在机器翻译中的应用",
            "强化学习算法优化研究",
            "5G通信系统中信号处理技术研究",
            "物联网中的数据传输安全研究"
        ]
        for i, student in enumerate(students):
            thesis = Thesis(
                student_id=student.id,
                title=thesis_titles[i],
                status="draft" if i < 2 else "proposal_approved"
            )
            theses.append(thesis)
        db.add_all(theses)
        
        # 创建联合培养单位
        joint_units = [
            JointTrainingUnit(
                code="UNIV001",
                name="清华大学深圳国际研究生院",
                contact_person="王老师",
                contact_phone="0755-12345678",
                address="深圳市南山区",
                api_endpoint="https://api.example.com/sync",
                is_active=True
            ),
            JointTrainingUnit(
                code="UNIV002",
                name="中国科学院深圳先进技术研究院",
                contact_person="赵老师",
                contact_phone="0755-87654321",
                address="深圳市南山区西丽",
                api_endpoint="https://api2.example.com/sync",
                is_active=True
            )
        ]
        db.add_all(joint_units)
        
        # 创建导师评价
        evaluations = []
        eval_contents = [
            "学习态度认真，科研能力强，能够独立完成研究任务。",
            "课程成绩优秀，积极参与学术讨论，具有良好的团队协作精神。",
            "研究方向明确，工作扎实，具有较强的创新能力。"
        ]
        for i, student in enumerate(students[:3]):
            evaluation = Evaluation(
                teacher_id=teacher1.id if i < 3 else teacher2.id,
                student_id=student.id,
                semester="2024秋季",
                content=eval_contents[i],
                score=90 + i*2
            )
            evaluations.append(evaluation)
        db.add_all(evaluations)
        
        db.commit()
        print("测试数据创建完成！")
        print("\n测试账号：")
        print("管理员: admin / 123456")
        print("学生: student001 - student005 / 123456")
        print("导师: teacher001 - teacher002 / 123456")
        
    except Exception as e:
        db.rollback()
        print(f"创建数据时出错: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
