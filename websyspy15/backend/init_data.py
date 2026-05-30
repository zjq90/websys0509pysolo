from datetime import datetime
from sqlalchemy.orm import Session

from app.database import SessionLocal, Base, engine
from app import models
from app.auth import get_password_hash

Base.metadata.create_all(bind=engine)


def init_database():
    db = SessionLocal()
    try:
        if not db.query(models.User).filter(models.User.username == "admin").first():
            admin = models.User(
                username="admin",
                email="admin@example.com",
                hashed_password=get_password_hash("admin123"),
                full_name="系统管理员",
                role="admin",
                department="管理部门",
                phone="13800000000"
            )
            db.add(admin)
        
        if not db.query(models.User).filter(models.User.username == "postdoc1").first():
            postdoc1 = models.User(
                username="postdoc1",
                email="postdoc1@example.com",
                hashed_password=get_password_hash("postdoc123"),
                full_name="张三",
                role="postdoc",
                department="计算机科学与技术学院",
                postdoc_number="BH2024001",
                phone="13800000001"
            )
            db.add(postdoc1)
        
        if not db.query(models.User).filter(models.User.username == "postdoc2").first():
            postdoc2 = models.User(
                username="postdoc2",
                email="postdoc2@example.com",
                hashed_password=get_password_hash("postdoc123"),
                full_name="李四",
                role="postdoc",
                department="计算机科学与技术学院",
                postdoc_number="BH2024002",
                phone="13800000002"
            )
            db.add(postdoc2)
        
        if not db.query(models.User).filter(models.User.username == "postdoc3").first():
            postdoc3 = models.User(
                username="postdoc3",
                email="postdoc3@example.com",
                hashed_password=get_password_hash("postdoc123"),
                full_name="王五",
                role="postdoc",
                department="生命科学学院",
                postdoc_number="BH2024003",
                phone="13800000003"
            )
            db.add(postdoc3)
        
        achievement_types = [
            {
                "code": "paper",
                "name": "代表性论文",
                "description": "发表的学术论文",
                "fields": {
                    "journal": {"label": "期刊名称", "type": "text", "required": True},
                    "publish_date": {"label": "发表日期", "type": "date", "required": True},
                    "authors": {"label": "作者列表", "type": "text", "required": True},
                    "volume": {"label": "卷期", "type": "text", "required": False},
                    "pages": {"label": "页码", "type": "text", "required": False},
                    "doi": {"label": "DOI", "type": "text", "required": False},
                    "citation_count": {"label": "引用次数", "type": "number", "required": False}
                }
            },
            {
                "code": "project",
                "name": "参与或主持的项目",
                "description": "参与或主持的科研项目",
                "fields": {
                    "project_no": {"label": "项目编号", "type": "text", "required": True},
                    "funding_source": {"label": "资金来源", "type": "text", "required": True},
                    "start_date": {"label": "开始日期", "type": "date", "required": True},
                    "end_date": {"label": "结束日期", "type": "date", "required": True},
                    "funding_amount": {"label": "资助金额(万元)", "type": "number", "required": True},
                    "role": {"label": "角色", "type": "select", "options": ["主持", "参与", "核心成员"], "required": True},
                    "description": {"label": "项目简介", "type": "textarea", "required": False}
                }
            },
            {
                "code": "patent",
                "name": "专利情况",
                "description": "已申请或授权的专利",
                "fields": {
                    "patent_no": {"label": "专利号", "type": "text", "required": True},
                    "patent_type": {"label": "专利类型", "type": "select", "options": ["发明专利", "实用新型", "外观设计"], "required": True},
                    "application_date": {"label": "申请日期", "type": "date", "required": True},
                    "authorization_date": {"label": "授权日期", "type": "date", "required": False},
                    "inventors": {"label": "发明人", "type": "text", "required": True},
                    "status": {"label": "状态", "type": "select", "options": ["申请中", "已授权", "已公开"], "required": True},
                    "abstract": {"label": "摘要", "type": "textarea", "required": False}
                }
            },
            {
                "code": "monograph",
                "name": "代表性专著",
                "description": "出版的学术专著",
                "fields": {
                    "publisher": {"label": "出版社", "type": "text", "required": True},
                    "publish_date": {"label": "出版日期", "type": "date", "required": True},
                    "isbn": {"label": "ISBN", "type": "text", "required": True},
                    "total_words": {"label": "总字数(万)", "type": "number", "required": False},
                    "authors": {"label": "作者", "type": "text", "required": True},
                    "edition": {"label": "版次", "type": "text", "required": False},
                    "description": {"label": "内容简介", "type": "textarea", "required": False}
                }
            },
            {
                "code": "research_result",
                "name": "科研成果",
                "description": "其他科研成果",
                "fields": {
                    "result_type": {"label": "成果类型", "type": "text", "required": True},
                    "appraisal_date": {"label": "鉴定日期", "type": "date", "required": False},
                    "appraisal_level": {"label": "鉴定等级", "type": "text", "required": False},
                    "participants": {"label": "参与人员", "type": "text", "required": True},
                    "description": {"label": "成果简介", "type": "textarea", "required": True}
                }
            },
            {
                "code": "award",
                "name": "奖励和荣誉称号",
                "description": "获得的奖励和荣誉",
                "fields": {
                    "award_name": {"label": "奖励名称", "type": "text", "required": True},
                    "award_level": {"label": "奖励等级", "type": "select", "options": ["国家级", "省部级", "校级", "其他"], "required": True},
                    "award_date": {"label": "获奖日期", "type": "date", "required": True},
                    "awarding_org": {"label": "颁奖单位", "type": "text", "required": True},
                    "rank": {"label": "排名", "type": "number", "required": False},
                    "description": {"label": "奖励说明", "type": "textarea", "required": False}
                }
            }
        ]
        
        for at in achievement_types:
            if not db.query(models.AchievementType).filter(models.AchievementType.code == at["code"]).first():
                db_type = models.AchievementType(**at)
                db.add(db_type)
        
        workflow_types = [
            {"code": "academic_exchange", "name": "学术交流申请", "description": "参加学术会议、访学等"},
            {"code": "research_cooperation", "name": "科研合作申请", "description": "与外单位的科研合作"},
            {"code": "training", "name": "综合能力培训申请", "description": "参加各类培训"},
            {"code": "fund", "name": "科研项目和基金申请", "description": "申请科研项目或基金"}
        ]
        
        for wt in workflow_types:
            if not db.query(models.WorkflowType).filter(models.WorkflowType.code == wt["code"]).first():
                db_wt = models.WorkflowType(**wt)
                db.add(db_wt)
        
        db.commit()
        
        workflow_types_db = db.query(models.WorkflowType).all()
        for wt in workflow_types_db:
            default_workflow = db.query(models.Workflow).filter(
                models.Workflow.workflow_type_id == wt.id,
                models.Workflow.is_default == True
            ).first()
            
            if not default_workflow:
                workflow = models.Workflow(
                    workflow_type_id=wt.id,
                    name=f"{wt.name}审批流程",
                    description=f"默认的{wt.name}审批流程",
                    is_default=True
                )
                db.add(workflow)
                db.flush()
                
                steps = [
                    {"step_order": 1, "step_name": "导师审核", "approver_role": "admin", "approver_department": None},
                    {"step_order": 2, "step_name": "学院审批", "approver_role": "admin", "approver_department": None},
                    {"step_order": 3, "step_name": "学校审批", "approver_role": "admin", "approver_department": None}
                ]
                
                for step in steps:
                    ws = models.WorkflowStep(workflow_id=workflow.id, **step)
                    db.add(ws)
        
        db.commit()
        print("数据库初始化完成！")
        print("默认账号：")
        print("  管理员: admin / admin123")
        print("  博士后: postdoc1 / postdoc123 (张三 - 计算机学院)")
        print("  博士后: postdoc2 / postdoc123 (李四 - 计算机学院)")
        print("  博士后: postdoc3 / postdoc123 (王五 - 生命科学学院)")
        
    except Exception as e:
        db.rollback()
        print(f"初始化失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
