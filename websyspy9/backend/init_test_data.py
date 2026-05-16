"""
测试数据初始化脚本
运行方式: python init_test_data.py
"""
import sys
from sqlalchemy.orm import Session
from config.database import get_db, engine
from models.models import Base, User, Role, Permission, RolePermission, Department, Semester, Teacher, Student, Classroom, Course, SystemTemplate
from utils.security import get_password_hash
from datetime import datetime


def init_roles_and_permissions(db: Session):
    """初始化角色和权限"""
    print("初始化角色和权限...")
    
    permissions_data = [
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
    for perm_data in permissions_data:
        perm = db.query(Permission).filter(Permission.code == perm_data["code"]).first()
        if not perm:
            perm = Permission(**perm_data)
            db.add(perm)
            db.flush()
        perm_objects.append(perm)
    db.commit()
    
    roles_data = [
        {"name": "超级管理员", "code": "admin", "description": "系统超级管理员，拥有所有权限", "is_system": True},
        {"name": "院系管理员", "code": "dept_admin", "description": "院系管理员，拥有本院系管理权限", "is_system": False},
        {"name": "教师用户", "code": "teacher", "description": "教师角色，拥有教学相关权限", "is_system": False},
        {"name": "学生用户", "code": "student", "description": "学生角色，拥有学生相关权限", "is_system": False},
    ]
    
    role_objects = []
    for role_data in roles_data:
        role = db.query(Role).filter(Role.code == role_data["code"]).first()
        if not role:
            role = Role(**role_data)
            db.add(role)
            db.flush()
        role_objects.append(role)
    db.commit()
    
    admin_role = db.query(Role).filter(Role.code == "admin").first()
    if admin_role:
        for perm in perm_objects:
            rp = db.query(RolePermission).filter(
                RolePermission.role_id == admin_role.id,
                RolePermission.permission_id == perm.id
            ).first()
            if not rp:
                rp = RolePermission(role_id=admin_role.id, permission_id=perm.id)
                db.add(rp)
        db.commit()
    
    print(f"✓ 初始化了 {len(perm_objects)} 个权限, {len(role_objects)} 个角色")
    return role_objects


def init_users(db: Session, roles):
    """初始化用户"""
    print("初始化用户...")
    
    admin_role = db.query(Role).filter(Role.code == "admin").first()
    
    users_data = [
        {"username": "admin", "password": "admin123", "real_name": "系统管理员", "role_id": admin_role.id if admin_role else None, "user_type": "admin", "is_active": True},
        {"username": "admin01", "password": "123456", "real_name": "管理员01", "role_id": admin_role.id if admin_role else None, "user_type": "admin", "is_active": True},
        {"username": "test_user", "password": "123456", "real_name": "测试用户", "role_id": None, "user_type": "admin", "is_active": True, "allow_login": True, "allow_modify": False},
    ]
    
    count = 0
    for user_data in users_data:
        user = db.query(User).filter(User.username == user_data["username"]).first()
        if not user:
            password = user_data.pop("password")
            user = User(**user_data, password=get_password_hash(password))
            db.add(user)
            count += 1
    db.commit()
    
    print(f"✓ 初始化了 {count} 个用户")


def init_departments(db: Session):
    """初始化部门"""
    print("初始化部门...")
    
    depts_data = [
        {"name": "计算机学院", "code": "cs", "description": "计算机科学与技术学院", "sort_order": 1},
        {"name": "数学学院", "code": "math", "description": "数学与统计学院", "sort_order": 2},
        {"name": "物理学院", "code": "phy", "description": "物理科学与技术学院", "sort_order": 3},
        {"name": "研究生院", "code": "grad", "description": "研究生院办公室", "sort_order": 4},
        {"name": "教务处", "code": "jwc", "description": "教务处办公室", "sort_order": 5},
    ]
    
    count = 0
    for dept_data in depts_data:
        dept = db.query(Department).filter(Department.code == dept_data["code"]).first()
        if not dept:
            dept = Department(**dept_data)
            db.add(dept)
            count += 1
    db.commit()
    
    print(f"✓ 初始化了 {count} 个部门")


def init_semesters(db: Session):
    """初始化学期"""
    print("初始化学期...")
    
    semesters_data = [
        {"name": "2024-2025学年第一学期", "code": "2024-2025-1", "year": 2024, "semester_type": "春季", "is_current": True, "is_active": True},
        {"name": "2023-2024学年第二学期", "code": "2023-2024-2", "year": 2023, "semester_type": "秋季", "is_current": False, "is_active": True},
        {"name": "2023-2024学年第一学期", "code": "2023-2024-1", "year": 2023, "semester_type": "春季", "is_current": False, "is_active": True},
        {"name": "2022-2023学年第二学期", "code": "2022-2023-2", "year": 2022, "semester_type": "秋季", "is_current": False, "is_active": False},
    ]
    
    count = 0
    for sem_data in semesters_data:
        sem = db.query(Semester).filter(Semester.code == sem_data["code"]).first()
        if not sem:
            sem = Semester(**sem_data)
            db.add(sem)
            count += 1
    db.commit()
    
    print(f"✓ 初始化了 {count} 个学期")


def init_teachers_and_students(db: Session):
    """初始化教师和学生"""
    print("初始化教师和学生...")
    
    teachers_data = [
        {"teacher_no": "T001", "name": "张三", "gender": "男", "title": "教授", "department": "计算机学院", "email": "zhangsan@example.com", "phone": "13800138001"},
        {"teacher_no": "T002", "name": "李四", "gender": "女", "title": "副教授", "department": "计算机学院", "email": "lisi@example.com", "phone": "13800138002"},
        {"teacher_no": "T003", "name": "王五", "gender": "男", "title": "讲师", "department": "数学学院", "email": "wangwu@example.com", "phone": "13800138003"},
        {"teacher_no": "T004", "name": "赵六", "gender": "女", "title": "教授", "department": "物理学院", "email": "zhaoliu@example.com", "phone": "13800138004"},
        {"teacher_no": "T005", "name": "钱七", "gender": "男", "title": "副教授", "department": "计算机学院", "email": "qianqi@example.com", "phone": "13800138005"},
    ]
    
    teacher_count = 0
    for teacher_data in teachers_data:
        teacher = db.query(Teacher).filter(Teacher.teacher_no == teacher_data["teacher_no"]).first()
        if not teacher:
            teacher = Teacher(**teacher_data)
            db.add(teacher)
            db.flush()
            teacher_count += 1
            
            user = db.query(User).filter(User.username == teacher_data["teacher_no"]).first()
            if not user:
                user = User(
                    username=teacher_data["teacher_no"],
                    password=get_password_hash("123456"),
                    real_name=teacher_data["name"],
                    email=teacher_data["email"],
                    phone=teacher_data["phone"],
                    user_type="teacher",
                    is_active=True
                )
                db.add(user)
                db.flush()
                teacher.user_id = user.id
    db.commit()
    
    students_data = [
        {"student_no": "S2024001", "name": "学生甲", "gender": "男", "major": "计算机科学与技术", "grade": "2024", "department": "计算机学院", "email": "s1@example.com", "phone": "15800138001"},
        {"student_no": "S2024002", "name": "学生乙", "gender": "女", "major": "软件工程", "grade": "2024", "department": "计算机学院", "email": "s2@example.com", "phone": "15800138002"},
        {"student_no": "S2024003", "name": "学生丙", "gender": "男", "major": "应用数学", "grade": "2024", "department": "数学学院", "email": "s3@example.com", "phone": "15800138003"},
        {"student_no": "S2023001", "name": "学生丁", "gender": "女", "major": "理论物理", "grade": "2023", "department": "物理学院", "email": "s4@example.com", "phone": "15800138004"},
        {"student_no": "S2023002", "name": "学生戊", "gender": "男", "major": "人工智能", "grade": "2023", "department": "计算机学院", "email": "s5@example.com", "phone": "15800138005"},
    ]
    
    student_count = 0
    for student_data in students_data:
        student = db.query(Student).filter(Student.student_no == student_data["student_no"]).first()
        if not student:
            student = Student(**student_data)
            db.add(student)
            db.flush()
            student_count += 1
            
            user = db.query(User).filter(User.username == student_data["student_no"]).first()
            if not user:
                user = User(
                    username=student_data["student_no"],
                    password=get_password_hash("123456"),
                    real_name=student_data["name"],
                    email=student_data["email"],
                    phone=student_data["phone"],
                    user_type="student",
                    is_active=True
                )
                db.add(user)
                db.flush()
                student.user_id = user.id
    db.commit()
    
    print(f"✓ 初始化了 {teacher_count} 个教师, {student_count} 个学生")


def init_classrooms_and_courses(db: Session):
    """初始化教室和课程"""
    print("初始化教室和课程...")
    
    classrooms_data = [
        {"name": "A101", "code": "A101", "building": "A栋教学楼", "capacity": 50, "equipment": "投影仪,空调"},
        {"name": "A102", "code": "A102", "building": "A栋教学楼", "capacity": 60, "equipment": "投影仪,空调,麦克风"},
        {"name": "B201", "code": "B201", "building": "B栋教学楼", "capacity": 100, "equipment": "投影仪,空调,多媒体设备"},
        {"name": "B202", "code": "B202", "building": "B栋教学楼", "capacity": 80, "equipment": "投影仪,空调"},
        {"name": "C301", "code": "C301", "building": "C栋实验楼", "capacity": 40, "equipment": "电脑,投影仪,空调"},
    ]
    
    classroom_count = 0
    for room_data in classrooms_data:
        room = db.query(Classroom).filter(Classroom.code == room_data["code"]).first()
        if not room:
            room = Classroom(**room_data)
            db.add(room)
            classroom_count += 1
    db.commit()
    
    semester = db.query(Semester).filter(Semester.is_current == True).first()
    teachers = db.query(Teacher).all()
    classrooms = db.query(Classroom).all()
    
    course_count = 0
    if semester and teachers and classrooms:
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
                course_count += 1
        db.commit()
    
    print(f"✓ 初始化了 {classroom_count} 个教室, {course_count} 门课程")


def init_templates(db: Session):
    """初始化系统模板"""
    print("初始化系统模板...")
    
    templates_data = [
        {"name": "成绩单模板", "code": "transcript", "type": "document", "content": "成绩单模板内容", "description": "用于打印学生成绩单的模板"},
        {"name": "通知书模板", "code": "notice", "type": "document", "content": "通知书模板内容", "description": "用于发放各类通知书的模板"},
        {"name": "课程表模板", "code": "schedule", "type": "document", "content": "课程表模板内容", "description": "用于打印课程表的模板"},
        {"name": "证明材料模板", "code": "certificate", "type": "document", "content": "证明材料模板内容", "description": "用于开具各类证明材料的模板"},
    ]
    
    count = 0
    for temp_data in templates_data:
        temp = db.query(SystemTemplate).filter(SystemTemplate.code == temp_data["code"]).first()
        if not temp:
            temp = SystemTemplate(**temp_data)
            db.add(temp)
            count += 1
    db.commit()
    
    print(f"✓ 初始化了 {count} 个系统模板")


def main():
    print("=" * 50)
    print("研究生后台管理系统 - 测试数据初始化")
    print("=" * 50)
    print()
    
    db = next(get_db())
    
    try:
        Base.metadata.create_all(bind=engine)
        print("✓ 数据库表创建完成")
        print()
        
        roles = init_roles_and_permissions(db)
        init_users(db, roles)
        init_departments(db)
        init_semesters(db)
        init_teachers_and_students(db)
        init_classrooms_and_courses(db)
        init_templates(db)
        
        print()
        print("=" * 50)
        print("测试数据初始化完成！")
        print()
        print("默认账号信息：")
        print("  - 管理员: admin / admin123")
        print("  - 管理员01: admin01 / 123456")
        print("  - 教师账号: T001-T005 / 123456")
        print("  - 学生账号: S2024001-S2023002 / 123456")
        print()
        print("测试功能说明:")
        print("  1. 使用 admin/admin123 登录系统")
        print("  2. 测试用户管理功能 - 可以控制用户登录和修改权限")
        print("  3. 测试模拟登录功能 - 可以模拟其他用户登录")
        print("  4. 测试角色权限管理 - 可配置不同角色的权限")
        print("  5. 测试基础数据管理 - 学期、教师、学生、教室、课程等")
        print()
        print("API文档地址: http://localhost:8000/docs")
        print("=" * 50)
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
