from app.database import engine, SessionLocal
from app.models.user import User
from app.models.topic_proposal import TopicProposal
from app.models.academic_seminar import AcademicSeminar
from app.models.mid_term_report import MidTermReport
from app.models.academic_exchange import AcademicExchange
from app.models.departure_assessment import DepartureAssessment, DepartureAssessmentMember
from app.models.departure_material import DepartureMaterial
from sqlalchemy.orm import Session


def seed_data():
    db = SessionLocal()
    try:
        if db.query(User).first():
            return

        admin = User(username="admin", password="123456", name="系统管理员", role="admin", department="博士后管理办公室", phone="13800000001", email="admin@postdoc.edu.cn")
        db.add(admin)
        db.commit()
        db.refresh(admin)

        postdocs = []
        postdoc_data = [
            ("zhangsan", "张三", "计算机科学与技术学院", "13800000002", "zhangsan@postdoc.edu.cn"),
            ("lisi", "李四", "材料科学与工程学院", "13800000003", "lisi@postdoc.edu.cn"),
            ("wangwu", "王五", "生命科学学院", "13800000004", "wangwu@postdoc.edu.cn"),
            ("zhaoliu", "赵六", "化学与化工学院", "13800000005", "zhaoliu@postdoc.edu.cn"),
            ("sunqi", "孙七", "物理学院", "13800000006", "sunqi@postdoc.edu.cn"),
        ]
        for uname, name, dept, phone, email in postdoc_data:
            u = User(username=uname, password="123456", name=name, role="postdoc", department=dept, phone=phone, email=email)
            db.add(u)
            db.commit()
            db.refresh(u)
            postdocs.append(u)

        for i, pd in enumerate(postdocs):
            tp = TopicProposal(
                user_id=pd.id,
                title=f"基于深度学习的{['图像识别', '材料性能预测', '基因表达分析', '新型催化剂研究', '量子计算优化'][i]}研究",
                research_field=["人工智能", "材料科学", "生物信息", "化学工程", "量子物理"][i],
                research_content=f"本研究旨在探索{['深度学习在图像识别领域的应用', '机器学习在材料性能预测中的方法', '基因表达数据的分析算法', '新型催化剂的合成路径', '量子计算的优化策略'][i]}，通过创新方法提高研究效率和精度。",
                expected_outcome="发表高水平论文2-3篇，申请专利1项",
                materials="开题报告.pdf,研究计划.docx",
                expert_name=["陈教授", "刘教授", "杨教授", "黄教授", "周教授"][i],
                expert_title="博士生导师",
                expert_unit=["清华大学", "北京大学", "复旦大学", "浙江大学", "南京大学"][i],
                expert_contact=f"expert{i+1}@university.edu.cn",
                status=["pending", "approved", "approved", "rejected", "pending"][i],
                review_result=["", "同意开题", "同意开题", "需修改后重新申请", ""][i],
                review_comment=["", "研究方向明确，可行性高", "研究方案合理，同意开题", "研究内容需进一步细化", ""][i],
                reviewer="系统管理员" if i in [1, 2, 3] else "",
            )
            db.add(tp)

        db.commit()

        seminar_data = [
            ("人工智能前沿技术研讨会", "张三", "清华大学", "2026-03-15", "学术报告厅A", "探讨AI最新进展", "completed", "approved"),
            ("新材料研究进展报告", "李四", "北京大学", "2026-04-20", "学术报告厅B", "新型纳米材料研究", "in_progress", "approved"),
            ("基因编辑技术学术报告", "王五", "复旦大学", "2026-05-10", "线上会议", "CRISPR技术应用", "not_started", "pending"),
            ("催化剂反应机理研讨", "赵六", "浙江大学", "2026-06-05", "化学楼201", "催化反应动力学", "not_started", "approved"),
            ("量子计算最新进展报告", "孙七", "南京大学", "2026-06-15", "物理楼301", "量子纠错算法", "in_progress", "pending"),
            ("机器学习在材料设计中的应用", "张三", "中科院", "2026-07-01", "学术报告厅A", "ML辅助材料设计", "not_started", "approved"),
        ]
        for i, (title, speaker, unit, date, loc, content, status, approval) in enumerate(seminar_data):
            uid = postdocs[i % 5].id
            s = AcademicSeminar(
                user_id=uid, title=title, speaker=speaker, speaker_unit=unit,
                seminar_date=date, location=loc, content=content,
                status=status, approval_status=approval,
                reviewer="系统管理员" if approval == "approved" else "",
                review_comment="同意举办" if approval == "approved" else "",
            )
            db.add(s)
        db.commit()

        for i, pd in enumerate(postdocs):
            mr = MidTermReport(
                user_id=pd.id,
                title=f"{'深度学习图像识别' if i==0 else '材料性能预测' if i==1 else '基因表达分析' if i==2 else '催化剂研究' if i==3 else '量子计算优化'}中期汇报",
                research_progress="已完成研究计划的60%，核心算法已实现并验证",
                achievements="已发表SCI论文1篇，投稿中1篇",
                problems="数据量不足，需补充实验数据",
                next_plan="继续收集数据，完成模型优化",
                materials="中期报告.pdf,论文副本.pdf",
                expert_name=["陈教授", "刘教授", "杨教授", "黄教授", "周教授"][i],
                expert_title="博士生导师",
                expert_unit=["清华大学", "北京大学", "复旦大学", "浙江大学", "南京大学"][i],
                expert_contact=f"expert{i+1}@university.edu.cn",
                status=["pending", "approved", "approved", "pending", "rejected"][i],
                result_level=["", "优秀", "良好", "", ""][i],
                review_result=["", "通过中期考核", "通过中期考核", "", "需补充材料后重新汇报"][i],
                review_comment=["", "研究进展顺利，成果突出", "研究进展正常", "", "研究进度滞后，需加强"][i],
                reviewer="系统管理员" if i in [1, 2, 4] else "",
            )
            db.add(mr)
        db.commit()

        exchange_data = [
            ("国际人工智能大会", "国际会议", "学术报告", "美国旧金山", "2026-03-01", "2026-03-07", "参加AAAI会议并做口头报告", "20000", "approved"),
            ("中日材料科学研讨会", "国际会议", "学术访问", "日本东京", "2026-05-15", "2026-05-22", "进行学术交流和合作研究", "15000", "approved"),
            ("全国生物信息学大会", "国内会议", "学术报告", "北京", "2026-06-10", "2026-06-12", "参加并展示研究成果", "5000", "pending"),
            ("化学工程前沿论坛", "国内会议", "学术访问", "上海", "2026-07-01", "2026-07-03", "访问复旦大学化学系", "3000", "pending"),
            ("量子物理国际研讨会", "国际会议", "学术报告", "德国柏林", "2026-08-10", "2026-08-17", "参加国际量子物理研讨会", "25000", "approved"),
        ]
        for i, (name, ptype, form, dest, sd, ed, content, budget, status) in enumerate(exchange_data):
            uid = postdocs[i].id
            e = AcademicExchange(
                user_id=uid, project_name=name, project_type=ptype, exchange_form=form,
                destination=dest, start_date=sd, end_date=ed, content=content, budget=budget,
                status=status, review_result="同意" if status == "approved" else "",
                review_comment="符合学术交流规定" if status == "approved" else "",
                reviewer="系统管理员" if status == "approved" else "",
            )
            db.add(e)
        db.commit()

        da = DepartureAssessment(
            task_name="2026年第一批出站考核",
            assessment_date="2026-06-20",
            location="博士后公寓会议室",
            participant_count=5,
            completion_status="in_progress",
            assessment_type="出站考核",
            target_type="已申请出站博士后",
            description="2026年度第一批博士后出站考核，包含5名博士后",
            created_by=admin.id,
        )
        db.add(da)
        db.commit()
        db.refresh(da)

        for pd in postdocs[:3]:
            m = DepartureAssessmentMember(
                assessment_id=da.id, user_id=pd.id, user_name=pd.name,
                target_status="已申请出站"
            )
            db.add(m)
        db.commit()

        da2 = DepartureAssessment(
            task_name="2026年延期出站专项考核",
            assessment_date="2026-09-15",
            location="行政楼305",
            participant_count=2,
            completion_status="pending",
            assessment_type="延期出站考核",
            target_type="延期出站",
            description="延期出站博士后专项考核",
            created_by=admin.id,
        )
        db.add(da2)
        db.commit()
        db.refresh(da2)

        for pd in postdocs[3:5]:
            m = DepartureAssessmentMember(
                assessment_id=da2.id, user_id=pd.id, user_name=pd.name,
                target_status="延期出站"
            )
            db.add(m)
        db.commit()

        for i, pd in enumerate(postdocs):
            dm = DepartureMaterial(
                user_id=pd.id,
                research_achievements=f"发表SCI论文{2+i}篇，EI论文{1+i}篇，获授权发明专利{i+1}项",
                papers=f"论文1：{['Deep Learning for Image Recognition', 'Material Property Prediction via ML', 'Gene Expression Analysis Method', 'Novel Catalyst Synthesis', 'Quantum Computing Optimization'][i]}\n论文2：{['Transfer Learning in CV', 'Nano-material Characterization', 'CRISPR Application Study', 'Catalytic Reaction Mechanism', 'Quantum Error Correction'][i]}",
                research_report=f"{'深度学习在图像识别中的应用研究总结报告' if i==0 else '材料性能预测方法研究总结报告' if i==1 else '基因表达分析算法研究总结报告' if i==2 else '新型催化剂研究总结报告' if i==3 else '量子计算优化策略研究总结报告'}",
                other_materials="科研成果清单.pdf,专利证书.pdf",
                status=["pending", "approved", "approved", "pending", "rejected"][i],
                result_level=["", "优秀", "良好", "", ""][i],
                review_result=["", "出站考核通过", "出站考核通过", "", "材料不完整，需补充"][i],
                review_comment=["", "科研成果丰硕，同意出站", "研究工作扎实，同意出站", "", "请补充实验数据和论文原文"][i],
                reviewer="系统管理员" if i in [1, 2, 4] else "",
            )
            db.add(dm)
        db.commit()

        print("测试数据初始化完成！")
    except Exception as e:
        print(f"初始化数据出错: {e}")
        db.rollback()
    finally:
        db.close()
