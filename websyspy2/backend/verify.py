import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("研究生学籍管理系统 - 后端验证")
print("=" * 60)

try:
    print("\n[1/6] 检查Python环境...")
    print(f"  Python版本: {sys.version}")
    
    print("\n[2/6] 导入核心依赖...")
    import fastapi
    print(f"  ✓ FastAPI: {fastapi.__version__}")
    
    import sqlalchemy
    print(f"  ✓ SQLAlchemy: {sqlalchemy.__version__}")
    
    import pydantic
    print(f"  ✓ Pydantic: {pydantic.__version__}")
    
    import uvicorn
    print(f"  ✓ Uvicorn: {uvicorn.__version__}")
    
    print("\n[3/6] 导入数据库模块...")
    from database.database import Base, engine, SessionLocal
    print("  ✓ 数据库连接模块")
    
    from database import models
    print("  ✓ 数据模型模块")
    
    print("\n[4/6] 创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("  ✓ 数据库表创建完成")
    
    print("\n[5/6] 导入工具模块...")
    from utils.auth import get_password_hash, verify_password
    print("  ✓ 认证工具模块")
    
    print("\n[6/6] 导入路由模块...")
    from routers import auth, students, payments, profile
    print("  ✓ 认证路由")
    print("  ✓ 学生管理路由")
    print("  ✓ 缴费管理路由")
    print("  ✓ 个人信息路由")
    
    print("\n" + "=" * 60)
    print("✓ 所有模块验证通过！")
    print("=" * 60)
    
    print("\n" + "-" * 60)
    print("下一步操作:")
    print("-" * 60)
    print("1. 初始化测试数据:")
    print("   python init_data.py")
    print()
    print("2. 启动后端服务:")
    print("   python main.py")
    print()
    print("3. 访问API文档:")
    print("   http://localhost:8000/docs")
    print()
    print("-" * 60)
    print("测试账号:")
    print("  管理员: admin / admin123")
    print("  学生: 2024001 / 123456")
    print("-" * 60)
    
except ImportError as e:
    print(f"\n✗ 导入错误: {e}")
    print("\n请先安装依赖:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ 错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
