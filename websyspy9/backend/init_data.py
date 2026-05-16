from sqlalchemy.orm import Session
from config.database import SessionLocal
from models.models import User, Role, Permission, RolePermission, Department, Semester, Teacher, Student, Classroom, Course, SystemTemplate
from utils.security import get_password_hash
from datetime import datetime


def init_roles_and_permissions(db: Session):
    permissions = [
        {"name": "用户管理", "code": "user:manage", "type": "menu", "path": "/users", "icon": "User", "sort_order": 1},
        {"name": "角色管理", "code": "role:manage", "type": "menu", "path": "/roles", "icon": "Lock", "sort_order": 2},
        {"name": "权限管理", "code": "perm:manage", "type": "menu", "path": "/permissions", "icon": "Key", "sort_order": 3},
        {"name": "部门管理", "code": "dept:manage", "type": "menu", "path": "/departments", "icon": "OfficeBuilding", "sort_order": 4},
        {"name": "菜单管理", "code": "menu:manage", "type": "menu", "path": "/menus", "icon": "Menu", "sort_order": 5},
        {"name": "学期管理", "code": "semester:manage", "type": "menu", "path": "/semesters", "icon": "Calendar", "sort_order": 6},
        {"name": "教师管理", "code": "teacher:manage", "type": "menu", "path": "/teachers", "icon": "Reading", "sort_order": 7},
        {"name": "学生管理", "code": "student:manage", "type": "menu", "path": "/students", "icon": "School", "sort_order": 8},
        {"name": "教室管理", "code": "classroom:manage", "type": "menu", "path": "/classrooms", "icon": "Home", "sort_order": 9},
        {"name": "课程管理", "code": "course:manage", "type": "menu", "path": "/courses", "icon": "Document", "sort_order": 10},
        {"name": "系统模板", "code": "template:manage", "type": "menu", "path": "/templates", "icon": "Files", "sort_order": 11},
    ]
    
    perm_objects = []
    for perm_data in permissions:
        perm = db.query(Permission).filter(Permission.code == perm_data["code"]).first()
        if not perm:
            perm = Permission(**perm_data)
            db.add(perm)
        perm_objects.append(perm)
    db.commit()
    
    admin_role = db.query(Role).filter(Role.code == "admin").first()
    if not admin_role:
        admin_role = Role(
            name="超级管理员",
            code="admin",
            description="系统超级管理员，拥有所有权限",
            is_system=True
        )
        db.add(admin_role)
        db.commit()
        db.refresh(admin_role)
    
    for perm in perm_objects:
        rp = db.query(RolePermission).filter(
            RolePermission.role_id == admin_role.id,
            RolePermission.permission_id == perm.id
        ).first()
        if not rp:
            rp = RolePermission(role_id=admin_role.id, permission_id=perm.id)
            db.add(rp)
    db.commit()
    
    return admin_role


def init_departments(db: Session):
    depts = [
        {"name": "计算机学院", "code": "cs", "description": "计算机科学与技术学院", "sort_order": 1},
        {"name": "数学学院", "code": "math", "description": "数学与统计学院", "sort_order": 2},
        {"name": "物理学院", "code": "phy", "description": "物理科学与技术学院", "sort_order": 3},
        {"name": "研究生院", "code": "grad", "description": "研究生院办公室", "sort_order": 4},
    ]
    
    for dept_data in depts:
        dept = db.query(Department).filter(Department.code == dept_data["code"]).first()
        if not dept:
            dept = Department(**dept_data)
            db.add(dept)
    db.commit()


def init_semesters(db: Session):
    semesters = [
        {"name": "2024-2025学年第一学期", "code": "2024-2025-1", "year": 2024, "semester_type": "春季", "is_current": True},
        {"name": "2023-2024学年第二学期", "code": "2023-2024-2", "year": 2023, "semester_type": "秋季", "is_current": False},
        {"name": "2023-2024学年第一学期", "code": "2023-2024-1", "year": 2023, "semester_type": "春季", "is_current": False},
    ]
    
    for sem_data in semesters:
        sem = db.query(Semester).filter(Semester.code == sem_data["code"]).first()
        if not sem:
            sem = Semester(**sem_data)
            db.add(sem)
    db.commit()


def init_teachers_and_users(db: Session, admin_role: Role):
    teachers_data = [
        {"teacher_no": "T001", "name": "张三", "gender": "男", "title": "教授", "department": "计算机学院", "email": "zhangsan@example.com", "phone": "13800138001"},
        {"teacher_no": "T002", "name": "李四", "gender": "女", "title": "副教授", "department": "计算机学院", "email": "lisi@example.com", "phone": "13800138002"},
        {"teacher_no": "T003", "name": "王五", "gender": "男", "title": "讲师", "department": "数学学院", "email": "wangwu@example.com", "phone": "13800138003"},
        {"teacher_no": "T004", "name": "赵六", "gender": "女", "title": "教授", "department": "物理学院", "email": "zhaoliu@example.com", "phone": "13800138004"},
    ]
    
    for teacher_data in teachers_data:
        teacher = db.query(Teacher).filter(Teacher.teacher_no == teacher_data["teacher_no"]).first()
        if not teacher:
            teacher = Teacher(**teacher_data)
            db.add(teacher)
            db.commit()
            db.refresh(teacher)
            
            user = db.query(User).filter(User.username == teacher_data["teacher_no"]).first()
            if not user:
                user = User(
                    username=teacher_data["teacher_no"],
                    password=get_password_hash("123456"),
                    real_name=teacher_data["name"],
                    email=teacher_data["email"],
                    phone=teacher_data["phone"],
                    role_id=admin_role.id,
                    user_type="teacher",
                    is_active=True
                )
                db.add(user)
                db.commit()
                db.refresh(user)
                
                teacher.user_id = user.id
                db.commit()


def init_students_and_users(db: Session, admin_role: Role):
    students_data = [
        {"student_no": "S2024001", "name": "学生甲", "gender": "男", "major": "计算机科学与技术", "grade": "2024", "department": "计算机学院", "email": "s1@example.com", "phone": "15800138001"},
        {"student_no": "S2024002", "name": "学生乙", "gender": "女", "major": "软件工程", "grade": "2024", "department": "计算机学院", "email": "s2@example.com", "phone": "15800138002"},
        {"student_no": "S2024003", "name": "学生丙", "gender": "男", "major": "应用数学", "grade": "2024", "department": "数学学院", "email": "s3@example.com", "phone": "15800138003"},
        {"student_no": "S2023001", "name": "学生丁", "gender": "女", "major": "理论物理", "grade": "2023", "department": "物理学院", "email": "s4@example.com", "phone": "15800138004"},
    ]
    
    for student_data in students_data:
        student = db.query(Student).filter(Student.student_no == student_data["student_no"]).first()
        if not student:
            student = Student(**student_data)
            db.add(student)
            db.commit()
            db.refresh(student)
            
            user = db.query(User).filter(User.username == student_data["student_no"]).first()
            if not user:
                user = User(
                    username=student_data["student_no"],
                    password=get_password_hash("123456"),
                    real_name=student_data["name"],
                    email=student_data["email"],
                    phone=student_data["phone"],
                    role_id=admin_role.id,
                    user_type="student",
                    is_active=True
                )
                db.add(user)
                db.commit()
                db.refresh(user)
                
                student.user_id = user.id
                db.commit()


def init_classrooms(db: Session):
    classrooms_data = [
        {"name": "A101", "code": "A101", "building": "A栋教学楼", "capacity": 50, "equipment": "投影仪,空调"},
        {"name": "A102", "code": "A102", "building": "A栋教学楼", "capacity": 60, "equipment": "投影仪,空调,麦克风"},
        {"name": "B201", "code": "B201", "building": "B栋教学楼", "capacity": 100, "equipment": "投影仪,空调,多媒体设备"},
        {"name": "B202", "code": "B202", "building": "B栋教学楼", "capacity": 80, "equipment": "投影仪,空调"},
        {"name": "C301", "code": "C301", "building": "C栋实验楼", "capacity": 40, "equipment": "电脑,投影仪,空调"},
    ]
    
    for room_data in classrooms_data:
        room = db.query(Classroom).filter(Classroom.code == room_data["code"]).first()
        if not room:
            room = Classroom(**room_data)
            db.add(room)
    db.commit()


def init_courses(db: Session):
    semester = db.query(Semester).filter(Semester.is_current == True).first()
    if not semester:
        return
    
    teachers = db.query(Teacher).all()
    classrooms = db.query(Classroom).all()
    
    if not teachers or not classrooms:
        return
    
    courses_data = [
        {"course_code": "CS101", "course_name": "高级程序设计", "course_type": "必修", "credits": 3, "hours": 48},
        {"course_code": "CS102", "course_name": "数据结构与算法", "course_type": "必修", "credits": 4, "hours": 64},
        {"course_code": "CS201", "course_name": "机器学习", "course_type": "选修", "credits": 3, "hours": 48},
        {"course_code": "MATH101", "course_name": "高等数学", "course_type": "必修", "credits": 4, "hours": 64},
        {"course_code": "PHY101", "course_name": "量子力学", "course_type": "必修", "credits": 3, "hours": 48},
    ]
    
    for i, course_data in enumerate(courses_data):
        course = db.query(Course).filter(Course.course_code == course_data["course_code"]).first()
        if not course:
            course = Course(
                **course_data,
                semester_id=semester.id,
                teacher_id=teachers[i % len(teachers)].id,
                classroom_id=classrooms[i % len(classrooms)].id
            )
            db.add(course)
    db.commit()


def init_templates(db: Session):
    templates_data = [
        {"name": "成绩单模板", "code": "transcript", "type": "document", "content": "成绩单模板内容", "description": "用于打印学生成绩单的模板"},
        {"name": "通知书模板", "code": "notice", "type": "document", "content": "通知书模板内容", "description": "用于发放各类通知书的模板"},
        {"name": "课程表模板", "code": "schedule", "type": "document", "content": "课程表模板内容", "description": "用于打印课程表的模板"},
    ]
    
    for temp_data in templates_data:
        temp = db.query(SystemTemplate).filter(SystemTemplate.code == temp_data["code"]).first()
        if not temp:
            temp = SystemTemplate(**temp_data)
            db.add(temp)
    db.commit()


def main():
    db = SessionLocal()
    try:
        print("开始初始化数据...")
        
        print("初始化角色和权限...")
        admin_role = init_roles_and_permissions(db)
        
        print("初始化部门数据...")
        init_departments(db)
        
        print("初始化学期数据...")
        init_semesters(db)
        
        print("初始化教师数据...")
        init_teachers_and_users(db, admin_role)
        
        print("初始化学生数据...")
        init_students_and_users(db, admin_role)
        
        print("初始化教室数据...")
        init_classrooms(db)
        
        print("初始化课程数据...")
        init_courses(db)
        
        print("初始化系统模板...")
        init_templates(db)
        
        print("数据初始化完成！")
        print("\n默认账号信息：")
        print("管理员: admin / admin123")
        print("教师账号: T001-T004 / 123456")
        print("学生账号: S2024001-S2023001 / 123456")
        
    except Exception as e:
        print(f"初始化失败: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
