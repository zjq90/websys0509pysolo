from sqlalchemy.orm import Session
from datetime import datetime, date, timedelta
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine
from app import models
from app.utils.security import hash_password


def seed_data():
    print("创建数据库表结构...")
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        print("开始生成测试数据...")
        
        if db.query(models.User).count() > 0:
            print("数据库已有数据，跳过生成。")
            return
        
        admin = models.User(
            username="admin",
            password_hash=hash_password("admin123"),
            real_name="系统管理员",
            email="admin@university.edu",
            phone="13800138000",
            role="admin",
            employee_id="ADM001",
            gender="男",
            department="人事处",
            title="管理员"
        )
        db.add(admin)
        db.flush()
        
        advisor_names = [
            ("张教授", "ADV001", "教授", "心血管内科", "内科学"),
            ("李教授", "ADV002", "教授", "神经外科", "外科学"),
            ("王教授", "ADV003", "研究员", "肿瘤研究所", "肿瘤学"),
            ("刘教授", "ADV004", "教授", "骨科", "外科学"),
            ("陈教授", "ADV005", "副教授", "呼吸内科", "内科学"),
            ("赵教授", "ADV006", "教授", "消化内科", "内科学"),
            ("孙教授", "ADV007", "研究员", "基础医学研究所", "分子生物学"),
            ("周教授", "ADV008", "教授", "儿科", "儿科学")
        ]
        
        advisors = []
        for i, (name, emp_id, title, dept, disc) in enumerate(advisor_names):
            advisor = models.User(
                username=f"advisor{i+1}",
                password_hash=hash_password("advisor123"),
                real_name=name,
                email=f"advisor{i+1}@university.edu",
                phone=f"138001380{i+1:02d}",
                role="advisor",
                employee_id=emp_id,
                gender="男" if i % 2 == 0 else "女",
                department=dept,
                title=title
            )
            db.add(advisor)
            db.flush()
            
            profile = models.AdvisorProfile(
                user_id=advisor.id,
                department=dept,
                discipline=disc,
                research_area=f"{disc}相关研究方向",
                mobile_station="临床医学博士后流动站",
                workstation="附属医院工作站",
                title_level="正高级" if "教授" in title or "研究员" in title else "副高级",
                is_in_library=True,
                recruitment_status="active"
            )
            db.add(profile)
            advisors.append(advisor)
        
        student_names = [
            ("小明", "STU001", "博士", "北京大学", "内科学"),
            ("小红", "STU002", "博士", "清华大学", "外科学"),
            ("小刚", "STU003", "博士", "复旦大学", "肿瘤学"),
            ("小丽", "STU004", "博士", "上海交通大学", "分子生物学"),
            ("小华", "STU005", "博士", "浙江大学", "儿科学"),
            ("小强", "STU006", "博士", "南京大学", "内科学"),
            ("小美", "STU007", "博士", "武汉大学", "外科学"),
            ("小军", "STU008", "博士", "中山大学", "肿瘤学"),
            ("小芳", "STU009", "博士", "四川大学", "基础医学"),
            ("小伟", "STU010", "博士", "华中科技大学", "临床医学")
        ]
        
        students = []
        for i, (name, stu_id, degree, school, major) in enumerate(student_names):
            student = models.User(
                username=f"student{i+1}",
                password_hash=hash_password("student123"),
                real_name=name,
                email=f"student{i+1}@university.edu",
                phone=f"139001390{i+1:02d}",
                role="student",
                employee_id=stu_id,
                gender="男" if i % 2 == 0 else "女",
                department="研究生院"
            )
            db.add(student)
            db.flush()
            
            profile = models.StudentProfile(
                user_id=student.id,
                education="博士研究生",
                degree=degree,
                graduation_school=school,
                graduation_major=major,
                graduation_date=date(2024, 6, 30),
                research_achievements={
                    "papers": [
                        {"title": f"{major}相关研究论文{i+1}", "journal": "SCI期刊", "year": 2023},
                        {"title": f"{major}相关研究论文{i+2}", "journal": "核心期刊", "year": 2022}
                    ],
                    "projects": [f"参与国家自然科学基金项目{i+1}"]
                }
            )
            db.add(profile)
            students.append(student)
        
        departments = [
            ("心血管内科", "MED001"),
            ("神经外科", "MED002"),
            ("肿瘤研究所", "MED003"),
            ("骨科", "MED004"),
            ("呼吸内科", "MED005"),
            ("消化内科", "MED006"),
            ("基础医学研究所", "MED007"),
            ("儿科", "MED008")
        ]
        for name, code in departments:
            db.add(models.Department(name=name, code=code, description=f"{name}科室"))
        
        disciplines = [
            ("内科学", "DISC001"),
            ("外科学", "DISC002"),
            ("肿瘤学", "DISC003"),
            ("儿科学", "DISC004"),
            ("分子生物学", "DISC005"),
            ("临床医学", "DISC006")
        ]
        for name, code in disciplines:
            db.add(models.Discipline(name=name, code=code, description=f"{name}学科"))
        
        stations = [
            ("临床医学博士后流动站", "STAT001", "mobile"),
            ("基础医学博士后流动站", "STAT002", "mobile"),
            ("附属医院工作站", "STAT003", "station"),
            ("医学研究院工作站", "STAT004", "station")
        ]
        for name, code, type_ in stations:
            db.add(models.MobileStation(name=name, code=code, type=type_, description=f"{name}"))
        
        now = datetime.utcnow()
        setting = models.RecruitmentSetting(
            name="2026年度博士后招录",
            year=2026,
            start_time=now - timedelta(days=30),
            end_time=now + timedelta(days=180),
            advisor_application_start=now - timedelta(days=30),
            advisor_application_end=now + timedelta(days=60),
            is_active=True,
            description="2026年度博士后招录工作安排"
        )
        db.add(setting)
        
        qualifications = []
        for i, advisor in enumerate(advisors):
            qual = models.AdvisorQualification(
                applicant_id=advisor.id,
                type="mobile" if i % 2 == 0 else "workstation",
                department=advisor.department,
                discipline=advisors[i].advisor_profile.discipline,
                research_area=f"心血管疾病发病机制与治疗研究" if i == 0 else f"神经系统疾病研究",
                mobile_station="临床医学博士后流动站",
                workstation="附属医院工作站",
                title=advisor.title,
                qualifications={
                    "education": "博士研究生",
                    "degree": "博士",
                    "graduation_school": "北京大学医学部",
                    "years_of_experience": 10 + i,
                    "awards": ["国家科技进步奖", "省部级科技进步奖"]
                },
                status="approved" if i < 6 else ("pending" if i == 6 else "rejected"),
                year=2026,
                approver_id=admin.id,
                approved_at=now - timedelta(days=20) if i < 6 else None,
                reject_reason="资格材料不完整" if i == 7 else None
            )
            db.add(qual)
            db.flush()
            qualifications.append(qual)
        
        recruitments = []
        for i, advisor in enumerate(advisors[:6]):
            recruitment = models.RecruitmentApplication(
                advisor_id=advisor.id,
                qualification_id=qualifications[i].id,
                type="mobile" if i % 2 == 0 else "workstation",
                planned_quota=2 if i % 2 == 0 else 1,
                research_projects={
                    "projects": [
                        {
                            "name": f"国家自然科学基金面上项目{i+1}",
                            "funding": "60万元",
                            "role": "负责人",
                            "period": "2024-2027"
                        },
                        {
                            "name": f"国家重点研发计划子课题{i+1}",
                            "funding": "200万元",
                            "role": "核心成员",
                            "period": "2023-2026"
                        }
                    ]
                },
                recruitment_requirements=f"要求具有{advisors[i].advisor_profile.discipline}相关专业博士学位，有相关研究经验者优先。具有良好的英文读写能力，能独立开展科研工作。",
                status="approved",
                year=2026,
                approver_id=admin.id,
                approved_at=now - timedelta(days=15)
            )
            db.add(recruitment)
            recruitments.append(recruitment)
        
        plan1 = models.RecruitmentPlan(
            name="2026年第一批博士后招录计划",
            type="mobile",
            year=2026,
            start_date=date(2026, 1, 1),
            end_date=date(2026, 6, 30),
            is_published=True,
            published_at=now - timedelta(days=10),
            description="2026年第一批流动站博士后招录计划",
            created_by=admin.id
        )
        db.add(plan1)
        db.flush()
        
        for i, recruitment in enumerate(recruitments[:3]):
            db.add(models.PlanAdvisor(
                plan_id=plan1.id,
                recruitment_id=recruitment.id,
                planned_quota=recruitment.planned_quota
            ))
        
        plan2 = models.RecruitmentPlan(
            name="2026年第二批博士后招录计划",
            type="workstation",
            year=2026,
            start_date=date(2026, 7, 1),
            end_date=date(2026, 12, 31),
            is_published=True,
            published_at=now - timedelta(days=5),
            description="2026年第二批工作站博士后招录计划",
            created_by=admin.id
        )
        db.add(plan2)
        db.flush()
        
        for i, recruitment in enumerate(recruitments[3:6]):
            db.add(models.PlanAdvisor(
                plan_id=plan2.id,
                recruitment_id=recruitment.id,
                planned_quota=recruitment.planned_quota
            ))
        
        plan3 = models.RecruitmentPlan(
            name="2027年第一批博士后招录计划",
            type="mobile",
            year=2027,
            start_date=date(2027, 1, 1),
            end_date=date(2027, 6, 30),
            is_published=False,
            description="2027年第一批博士后招录计划（待发布）",
            created_by=admin.id
        )
        db.add(plan3)
        
        process = models.ApprovalProcess(
            name="博士后招录审批流程",
            stages=[
                {"name": "资料初审", "order": 1, "description": "管理员审核报名材料"},
                {"name": "导师面试", "order": 2, "description": "导师面试并给出评价"},
                {"name": "学员管理员审核", "order": 3, "description": "学员管理员综合审核"},
                {"name": "预录用", "order": 4, "description": "确定预录用名单"}
            ],
            is_active=True
        )
        db.add(process)
        
        statuses = ["pending", "reviewing", "interview", "final_review", "admitted", "rejected"]
        stages = ["资料初审", "导师面试", "学员管理员审核", "预录用", "已完成", "已完成"]
        
        for i, student in enumerate(students[:8]):
            status_idx = i % len(statuses)
            application = models.Application(
                student_id=student.id,
                plan_id=plan1.id if i % 2 == 0 else plan2.id,
                recruitment_id=recruitments[i % len(recruitments[:6])].id,
                advisor_id=recruitments[i % len(recruitments[:6])].advisor_id,
                year=2026,
                status=statuses[status_idx],
                current_stage=stages[status_idx],
                basic_info={
                    "name": student.real_name,
                    "gender": student.gender,
                    "birthday": f"199{i}-06-15",
                    "ethnicity": "汉族",
                    "political_status": "中共党员" if i % 3 == 0 else "群众",
                    "marital_status": "未婚"
                },
                research_achievements={
                    "papers": [
                        {"title": "相关研究论文1", "journal": "SCI", "year": 2023, "citations": 10 + i},
                        {"title": "相关研究论文2", "journal": "核心期刊", "year": 2022, "citations": 5 + i}
                    ],
                    "awards": ["国家奖学金", "优秀毕业生"]
                },
                scores={
                    "written_exam": 85 + i,
                    "interview": 80 + i,
                    "comprehensive": 82.5 + i
                } if status_idx > 1 else None,
                final_decision="admitted" if status_idx == 4 else ("rejected" if status_idx == 5 else None)
            )
            db.add(application)
            db.flush()
            
            for j in range(min(status_idx, 4)):
                record = models.ApprovalRecord(
                    application_id=application.id,
                    stage=stages[j],
                    status="approved",
                    comment=f"{stages[j]}通过，同意进入下一阶段",
                    approver_id=admin.id,
                    approved_at=now - timedelta(days=(status_idx - j) * 5)
                )
                db.add(record)
        
        db.commit()
        
        print("测试数据生成完成！")
        print("=" * 50)
        print("管理员账号: admin / admin123")
        print("导师账号: advisor1-advisor8 / advisor123")
        print("学生账号: student1-student10 / student123")
        print("=" * 50)
        
    except Exception as e:
        print(f"生成测试数据失败: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
