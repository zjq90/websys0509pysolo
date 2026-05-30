"""
博士后进出站管理系统 - 数据库初始化与测试数据生成
创建所有表结构并插入测试数据
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from datetime import date, datetime, timedelta
from app.database import engine, SessionLocal, Base
from app.models.models import (
    User, PostdocProfile, StudyAbroad, Education, WorkExperience,
    ResearchProject, Application, Checkin, CheckinNotice,
    AssessmentSetting, Assessment, ExitRequirement, ExitRequirementRecord
)
import hashlib


def hash_password(password: str) -> str:
    """密码哈希"""
    return hashlib.sha256(password.encode()).hexdigest()


def init_db():
    """初始化数据库，创建所有表"""
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成")


def seed_test_data():
    """插入测试数据"""
    db = SessionLocal()

    try:
        if db.query(User).first():
            print("数据库已有数据，跳过测试数据插入")
            return

        # ==================== 创建管理员 ====================
        admin = User(
            username="admin",
            password_hash=hash_password("123456"),
            real_name="系统管理员",
            role="admin",
            phone="13800000001",
            email="admin@postdoc.edu.cn"
        )
        db.add(admin)

        # ==================== 创建博士后用户及资料 ====================
        postdocs_data = [
            {
                "username": "zhangwei", "real_name": "张伟", "gender": "男",
                "department": "计算机科学与技术学院", "discipline": "计算机科学",
                "political_status": "中共党员", "title_level": "副研究员",
                "station_type": "workstation", "station_status": "in_station",
                "entry_date": date(2024, 3, 1), "expected_exit_date": date(2026, 3, 1),
                "nationality": "中国", "ethnicity": "汉族", "phone": "13800000010",
                "email": "zhangwei@postdoc.edu.cn", "employee_no": "BSH2024001",
                "research_direction": "人工智能与机器学习", "supervisor": "李教授",
                "co_supervisor": "王教授", "birth_date": date(1990, 5, 15)
            },
            {
                "username": "liuna", "real_name": "刘娜", "gender": "女",
                "department": "生命科学学院", "discipline": "生物学",
                "political_status": "共青团员", "title_level": "助理研究员",
                "station_type": "mobile_station", "station_status": "in_station",
                "entry_date": date(2024, 6, 15), "expected_exit_date": date(2026, 6, 15),
                "nationality": "中国", "ethnicity": "汉族", "phone": "13800000011",
                "email": "liuna@postdoc.edu.cn", "employee_no": "BSH2024002",
                "research_direction": "基因编辑技术", "supervisor": "赵教授",
                "co_supervisor": "钱教授", "birth_date": date(1992, 8, 20)
            },
            {
                "username": "wangqiang", "real_name": "王强", "gender": "男",
                "department": "材料科学与工程学院", "discipline": "材料科学",
                "political_status": "群众", "title_level": "副研究员",
                "station_type": "workstation", "station_status": "in_station",
                "entry_date": date(2023, 9, 1), "expected_exit_date": date(2025, 9, 1),
                "nationality": "中国", "ethnicity": "回族", "phone": "13800000012",
                "email": "wangqiang@postdoc.edu.cn", "employee_no": "BSH2023001",
                "research_direction": "新型纳米材料", "supervisor": "孙教授",
                "birth_date": date(1989, 3, 10)
            },
            {
                "username": "chenmei", "real_name": "陈梅", "gender": "女",
                "department": "化学与化工学院", "discipline": "化学",
                "political_status": "中共党员", "title_level": "研究员",
                "station_type": "workstation", "station_status": "out_station",
                "entry_date": date(2022, 3, 1), "expected_exit_date": date(2024, 3, 1),
                "actual_exit_date": date(2024, 2, 28),
                "nationality": "中国", "ethnicity": "汉族", "phone": "13800000013",
                "email": "chenmei@postdoc.edu.cn", "employee_no": "BSH2022001",
                "research_direction": "有机合成化学", "supervisor": "周教授",
                "birth_date": date(1988, 11, 5)
            },
            {
                "username": "zhaoyang", "real_name": "赵阳", "gender": "男",
                "department": "物理学院", "discipline": "物理学",
                "political_status": "民主建国会", "title_level": "助理研究员",
                "station_type": "mobile_station", "station_status": "in_station",
                "entry_date": date(2025, 1, 10), "expected_exit_date": date(2027, 1, 10),
                "nationality": "中国", "ethnicity": "汉族", "phone": "13800000014",
                "email": "zhaoyang@postdoc.edu.cn", "employee_no": "BSH2025001",
                "research_direction": "量子计算", "supervisor": "吴教授",
                "birth_date": date(1993, 7, 22)
            },
            {
                "username": "sunli", "real_name": "孙丽", "gender": "女",
                "department": "医学院", "discipline": "临床医学",
                "political_status": "中共党员", "title_level": "副研究员",
                "station_type": "workstation", "station_status": "not_entered",
                "nationality": "中国", "ethnicity": "满族", "phone": "13800000015",
                "email": "sunli@postdoc.edu.cn",
                "research_direction": "肿瘤免疫治疗", "supervisor": "郑教授",
                "birth_date": date(1991, 4, 18)
            },
            {
                "username": "huanghai", "real_name": "黄海", "gender": "男",
                "department": "计算机科学与技术学院", "discipline": "软件工程",
                "political_status": "共青团员", "title_level": "助理研究员",
                "station_type": "mobile_station", "station_status": "in_station",
                "entry_date": date(2024, 9, 1), "expected_exit_date": date(2026, 9, 1),
                "nationality": "中国", "ethnicity": "汉族", "phone": "13800000016",
                "email": "huanghai@postdoc.edu.cn", "employee_no": "BSH2024003",
                "research_direction": "大数据与云计算", "supervisor": "李教授",
                "birth_date": date(1994, 1, 8)
            },
            {
                "username": "wuxia", "real_name": "吴霞", "gender": "女",
                "department": "生命科学学院", "discipline": "生态学",
                "political_status": "群众", "title_level": "副研究员",
                "station_type": "workstation", "station_status": "withdrawn",
                "entry_date": date(2023, 3, 1), "expected_exit_date": date(2025, 3, 1),
                "actual_exit_date": date(2024, 6, 15),
                "nationality": "中国", "ethnicity": "壮族", "phone": "13800000017",
                "email": "wuxia@postdoc.edu.cn", "employee_no": "BSH2023002",
                "research_direction": "生态系统恢复", "supervisor": "冯教授",
                "birth_date": date(1990, 9, 30)
            },
        ]

        for pd in postdocs_data:
            user_data = {k: pd[k] for k in ["username", "real_name", "phone", "email"]}
            profile_fields = ["gender", "department", "discipline", "political_status", "title_level",
                             "station_type", "station_status", "entry_date", "expected_exit_date",
                             "actual_exit_date", "nationality", "ethnicity", "employee_no",
                             "research_direction", "supervisor", "co_supervisor", "birth_date"]

            user = User(
                username=user_data["username"],
                password_hash=hash_password("123456"),
                real_name=user_data["real_name"],
                role="postdoc",
                phone=user_data["phone"],
                email=user_data["email"]
            )
            db.add(user)
            db.flush()

            profile_kwargs = {"user_id": user.id}
            for field in profile_fields:
                if field in pd:
                    profile_kwargs[field] = pd[field]

            profile = PostdocProfile(**profile_kwargs)
            db.add(profile)

        db.flush()

        # ==================== 留学经历 ====================
        study_abroad_data = [
            {"user_idx": 0, "country": "美国", "university": "MIT", "start_date": date(2019, 9, 1), "end_date": date(2020, 9, 1), "research_topic": "深度学习在自然语言处理中的应用"},
            {"user_idx": 1, "country": "英国", "university": "Cambridge University", "start_date": date(2020, 1, 1), "end_date": date(2021, 1, 1), "research_topic": "CRISPR基因编辑技术"},
            {"user_idx": 4, "country": "日本", "university": "东京大学", "start_date": date(2021, 4, 1), "end_date": date(2022, 3, 31), "research_topic": "量子通信"},
        ]

        users = db.query(User).filter(User.role == "postdoc").all()
        profiles = db.query(PostdocProfile).all()

        for sa in study_abroad_data:
            profile = profiles[sa["user_idx"]]
            record = StudyAbroad(
                profile_id=profile.id,
                country=sa["country"],
                university=sa["university"],
                start_date=sa["start_date"],
                end_date=sa["end_date"],
                research_topic=sa["research_topic"]
            )
            db.add(record)

        # ==================== 学习经历 ====================
        education_data = [
            {"user_idx": 0, "school": "清华大学", "major": "计算机科学与技术", "degree": "doctor", "start_date": date(2016, 9, 1), "end_date": date(2021, 6, 30)},
            {"user_idx": 0, "school": "北京大学", "major": "软件工程", "degree": "master", "start_date": date(2014, 9, 1), "end_date": date(2016, 6, 30)},
            {"user_idx": 1, "school": "复旦大学", "major": "生物技术", "degree": "doctor", "start_date": date(2017, 9, 1), "end_date": date(2022, 6, 30)},
            {"user_idx": 2, "school": "浙江大学", "major": "材料科学", "degree": "doctor", "start_date": date(2016, 9, 1), "end_date": date(2021, 6, 30)},
            {"user_idx": 3, "school": "南京大学", "major": "有机化学", "degree": "doctor", "start_date": date(2015, 9, 1), "end_date": date(2020, 6, 30)},
            {"user_idx": 4, "school": "中国科学技术大学", "major": "物理学", "degree": "doctor", "start_date": date(2018, 9, 1), "end_date": date(2023, 6, 30)},
        ]

        for edu in education_data:
            profile = profiles[edu["user_idx"]]
            record = Education(
                profile_id=profile.id,
                school=edu["school"],
                major=edu["major"],
                degree=edu["degree"],
                start_date=edu["start_date"],
                end_date=edu["end_date"]
            )
            db.add(record)

        # ==================== 工作经历 ====================
        work_data = [
            {"user_idx": 0, "company": "华为技术有限公司", "position": "算法工程师", "start_date": date(2021, 7, 1), "end_date": date(2023, 12, 31)},
            {"user_idx": 2, "company": "中国科学院", "position": "助理研究员", "start_date": date(2021, 7, 1), "end_date": date(2023, 8, 31)},
            {"user_idx": 3, "company": "某医药集团研发中心", "position": "高级研究员", "start_date": date(2020, 7, 1), "end_date": date(2022, 2, 28)},
        ]

        for w in work_data:
            profile = profiles[w["user_idx"]]
            record = WorkExperience(
                profile_id=profile.id,
                company=w["company"],
                position=w["position"],
                start_date=w["start_date"],
                end_date=w["end_date"]
            )
            db.add(record)

        # ==================== 科研项目 ====================
        project_data = [
            {"user_idx": 0, "project_name": "基于深度学习的智能推荐系统研究", "project_type": "national", "project_level": "重点项目", "role": "项目负责人", "funding": 50.0, "start_date": date(2024, 4, 1), "end_date": date(2026, 4, 1), "status": "ongoing"},
            {"user_idx": 0, "project_name": "多模态大模型关键技术", "project_type": "provincial", "project_level": "面上项目", "role": "核心成员", "funding": 30.0, "start_date": date(2024, 6, 1), "end_date": date(2025, 12, 31), "status": "ongoing"},
            {"user_idx": 1, "project_name": "新型基因编辑工具的开发与应用", "project_type": "national", "project_level": "青年项目", "role": "项目负责人", "funding": 25.0, "start_date": date(2024, 7, 1), "end_date": date(2026, 7, 1), "status": "ongoing"},
            {"user_idx": 2, "project_name": "高性能纳米复合材料的制备与表征", "project_type": "national", "project_level": "重点项目", "role": "项目负责人", "funding": 80.0, "start_date": date(2023, 10, 1), "end_date": date(2025, 10, 1), "status": "ongoing"},
            {"user_idx": 3, "project_name": "绿色催化合成新方法研究", "project_type": "provincial", "project_level": "重点项目", "role": "核心成员", "funding": 40.0, "start_date": date(2022, 6, 1), "end_date": date(2024, 5, 31), "status": "completed"},
            {"user_idx": 4, "project_name": "量子纠错码的构造与优化", "project_type": "national", "project_level": "青年项目", "role": "项目负责人", "funding": 30.0, "start_date": date(2025, 2, 1), "end_date": date(2027, 2, 1), "status": "ongoing"},
        ]

        for p in project_data:
            profile = profiles[p["user_idx"]]
            record = ResearchProject(
                profile_id=profile.id,
                project_name=p["project_name"],
                project_type=p["project_type"],
                project_level=p["project_level"],
                role=p["role"],
                funding=p["funding"],
                start_date=p["start_date"],
                end_date=p["end_date"],
                status=p["status"]
            )
            db.add(record)

        # ==================== 进出站申请 ====================
        app_data = [
            {"user_idx": 0, "application_type": "entry", "status": "approved", "employee_no": "BSH2024001", "department": "计算机科学与技术学院", "station_type": "workstation", "entry_date": date(2024, 3, 1), "expected_exit_date": date(2026, 3, 1), "reason": "希望在计算机科学与技术领域深入研究人工智能技术", "review_comment": "同意进站"},
            {"user_idx": 1, "application_type": "entry", "status": "approved", "employee_no": "BSH2024002", "department": "生命科学学院", "station_type": "mobile_station", "entry_date": date(2024, 6, 15), "expected_exit_date": date(2026, 6, 15), "reason": "从事基因编辑前沿技术研究", "review_comment": "同意进站"},
            {"user_idx": 5, "application_type": "entry", "status": "pending", "employee_no": "BSH2025002", "department": "医学院", "station_type": "workstation", "entry_date": date(2025, 6, 1), "expected_exit_date": date(2027, 6, 1), "reason": "拟在肿瘤免疫治疗方向开展博士后研究工作", "materials": '["进站申请表.pdf","博士学位证.pdf"]'},
            {"user_idx": 3, "application_type": "entry", "status": "approved", "employee_no": "BSH2022001", "department": "化学与化工学院", "station_type": "workstation", "entry_date": date(2022, 3, 1), "expected_exit_date": date(2024, 3, 1), "reason": "有机合成化学方向博士后研究", "review_comment": "同意进站"},
            {"user_idx": 2, "application_type": "extension_exit", "status": "pending", "employee_no": "BSH2023001", "department": "材料科学与工程学院", "extension_months": 6, "reason": "科研项目尚未完成，申请延期6个月", "review_comment": None},
            {"user_idx": 7, "application_type": "withdraw", "status": "approved", "employee_no": "BSH2023002", "department": "生命科学学院", "reason": "个人原因申请退站", "review_comment": "同意退站"},
        ]

        for a in app_data:
            user = users[a["user_idx"]]
            record = Application(
                user_id=user.id,
                application_type=a["application_type"],
                status=a["status"],
                employee_no=a.get("employee_no"),
                department=a.get("department"),
                station_type=a.get("station_type"),
                entry_date=a.get("entry_date"),
                expected_exit_date=a.get("expected_exit_date"),
                extension_months=a.get("extension_months"),
                reason=a.get("reason"),
                remark=a.get("remark"),
                review_comment=a.get("review_comment"),
                materials=a.get("materials"),
                application_date=a.get("entry_date", date.today()),
                reviewer_id=1 if a["status"] == "approved" else None,
                review_time=datetime.now() if a["status"] == "approved" else None
            )
            db.add(record)

        # ==================== 报到记录 ====================
        checkin_data = [
            {"user_idx": 0, "checkin_method": "qrcode"},
            {"user_idx": 1, "checkin_method": "manual"},
            {"user_idx": 4, "checkin_method": "qrcode"},
        ]

        for c in checkin_data:
            user = users[c["user_idx"]]
            profile = profiles[c["user_idx"]]
            record = Checkin(
                user_id=user.id,
                employee_no=profile.employee_no,
                real_name=user.real_name,
                department=profile.department,
                checkin_time=datetime.now() - timedelta(days=5 - c["user_idx"]),
                checkin_method=c["checkin_method"],
                status="checked_in"
            )
            db.add(record)

        # ==================== 报到须知 ====================
        notice = CheckinNotice(
            title="博士后入站报到须知",
            content="1. 请携带博士学位证书原件及复印件\n2. 请携带身份证原件及复印件\n3. 请携带近期免冠照片2张\n4. 请提前完成线上信息填报\n5. 报到时间：工作日上午9:00-11:30，下午14:00-17:00\n6. 报到地点：行政楼302室博士后管理办公室",
            is_active=True
        )
        db.add(notice)

        # ==================== 考核设置 ====================
        assessment_settings_data = [
            {"assessment_type": "opening", "department": None, "preset_date": date(2025, 7, 1), "duration_days": 30, "reminder_days_before": 7},
            {"assessment_type": "midterm", "department": None, "preset_date": date(2025, 12, 1), "duration_days": 30, "reminder_days_before": 7},
            {"assessment_type": "exit", "department": None, "preset_date": date(2026, 3, 1), "duration_days": 30, "reminder_days_before": 14},
        ]

        for s in assessment_settings_data:
            setting = AssessmentSetting(**s)
            db.add(setting)

        # ==================== 考核记录 ====================
        assessment_records_data = [
            {"user_idx": 0, "assessment_type": "opening", "title": "基于深度学习的智能推荐系统开题报告", "content": "研究背景、研究目标、技术路线等", "status": "passed", "score": 92.0, "comment": "研究方案设计合理，技术路线清晰"},
            {"user_idx": 0, "assessment_type": "exit", "title": "基于深度学习的智能推荐系统出站考核报告", "content": "研究成果总结、论文发表情况、项目完成情况", "status": "passed", "score": 95.0, "comment": "研究成果丰硕，达到出站要求"},
            {"user_idx": 1, "assessment_type": "opening", "title": "新型基因编辑工具开发开题报告", "content": "研究背景、研究目标、技术路线等", "status": "passed", "score": 88.0, "comment": "研究内容具有创新性"},
            {"user_idx": 2, "assessment_type": "midterm", "title": "高性能纳米复合材料中期考核报告", "content": "阶段性成果、存在问题、下一步计划", "status": "submitted"},
        ]

        for ar in assessment_records_data:
            user = users[ar["user_idx"]]
            record = Assessment(
                user_id=user.id,
                assessment_type=ar["assessment_type"],
                title=ar["title"],
                content=ar["content"],
                submit_date=date.today() - timedelta(days=10),
                status=ar["status"],
                score=ar.get("score"),
                comment=ar.get("comment"),
                reviewer_id=1 if ar.get("score") else None,
                review_time=datetime.now() if ar.get("score") else None
            )
            db.add(record)

        # ==================== 出站条件 ====================
        exit_requirements_data = [
            {"name": "发表SCI论文", "description": "以第一作者或通讯作者发表SCI收录论文", "requirement_type": "paper", "min_count": 2},
            {"name": "主持科研项目", "description": "主持国家级或省部级科研项目", "requirement_type": "project", "min_count": 1},
            {"name": "通过出站考核", "description": "通过博士后出站考核评审", "requirement_type": "assessment", "min_count": 1},
            {"name": "发明专利", "description": "获得发明专利授权或申请", "requirement_type": "patent", "min_count": 1},
        ]

        for er in exit_requirements_data:
            req = ExitRequirement(**er)
            db.add(req)

        db.flush()

        # ==================== 出站条件达成记录 ====================
        reqs = db.query(ExitRequirement).all()
        exit_records_data = [
            {"user_idx": 0, "req_idx": 0, "completed_count": 3, "evidence": '["论文1.pdf","论文2.pdf","论文3.pdf"]'},
            {"user_idx": 0, "req_idx": 1, "completed_count": 2, "evidence": '["项目1.pdf","项目2.pdf"]'},
            {"user_idx": 0, "req_idx": 2, "completed_count": 2},
            {"user_idx": 0, "req_idx": 3, "completed_count": 1, "evidence": '["专利1.pdf"]'},
            {"user_idx": 1, "req_idx": 0, "completed_count": 1, "evidence": '["论文1.pdf"]'},
            {"user_idx": 1, "req_idx": 1, "completed_count": 1, "evidence": '["项目1.pdf"]'},
            {"user_idx": 1, "req_idx": 2, "completed_count": 0},
            {"user_idx": 1, "req_idx": 3, "completed_count": 0},
        ]

        for er in exit_records_data:
            user = users[er["user_idx"]]
            req = reqs[er["req_idx"]]
            is_qualified = er["completed_count"] >= req.min_count
            record = ExitRequirementRecord(
                user_id=user.id,
                requirement_id=req.id,
                completed_count=er["completed_count"],
                evidence=er.get("evidence"),
                is_qualified=is_qualified
            )
            db.add(record)

        db.commit()
        print("测试数据插入完成！")
        print(f"  - 管理员: admin / 123456")
        print(f"  - 博士后: zhangwei / 123456, liuna / 123456 等")

    except Exception as e:
        print(f"插入测试数据出错: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    seed_test_data()
