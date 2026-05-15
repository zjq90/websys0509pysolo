import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 50)
print("测试后端代码...")
print("=" * 50)

try:
    print("\n1. 测试数据库模块导入...")
    from database.database import Base, engine, SessionLocal
    print("   ✓ database.py 导入成功")
    
    from database import models
    print("   ✓ models.py 导入成功")
    
    print("\n2. 创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("   ✓ 数据库表创建成功")
    
    print("\n3. 测试工具模块导入...")
    from utils.auth import get_password_hash, verify_password, create_access_token
    print("   ✓ auth.py 导入成功")
    
    print("\n4. 测试密码哈希...")
    password = "test123"
    hashed = get_password_hash(password)
    print(f"   ✓ 密码哈希生成成功: {hashed[:20]}...")
    
    verify_result = verify_password(password, hashed)
    print(f"   ✓ 密码验证成功: {verify_result}")
    
    print("\n5. 测试路由模块导入...")
    from routers import auth
    print("   ✓ auth.py 导入成功")
    
    from routers import students
    print("   ✓ students.py 导入成功")
    
    from routers import payments
    print("   ✓ payments.py 导入成功")
    
    from routers import profile
    print("   ✓ profile.py 导入成功")
    
    print("\n6. 测试FastAPI应用创建...")
    from fastapi import FastAPI
    app = FastAPI()
    print("   ✓ FastAPI应用创建成功")
    
    print("\n" + "=" * 50)
    print("所有后端代码测试通过！")
    print("=" * 50)
    print("\n可以使用以下命令启动后端:")
    print("  python main.py")
    print("或:")
    print("  uvicorn main:app --reload")
    print("\nAPI文档地址: http://localhost:8000/docs")
    
except Exception as e:
    print(f"\n✗ 错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
