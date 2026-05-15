#!/usr/bin/env python
"""测试所有模块导入"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("测试模块导入")
print("=" * 60)

errors = []

# 测试 1: 导入 schemas
try:
    print("\n[1/6] 导入 schemas.schemas...")
    from schemas.schemas import (
        UserRole, UserBase, UserCreate, UserUpdate, UserLogin, UserResponse,
        Token, TokenData,
        StudentBase, StudentCreate, StudentUpdate, StudentResponse,
        EnrollmentBase, EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse,
        RegistrationBase, RegistrationCreate, RegistrationUpdate, RegistrationResponse,
        StudentStatusChangeBase, StudentStatusChangeCreate, StudentStatusChangeUpdate, StudentStatusChangeResponse,
        PaymentBase, PaymentCreate, PaymentUpdate, PaymentResponse,
        EducationRecordBase, EducationRecordCreate, EducationRecordUpdate, EducationRecordResponse,
        AwardBase, AwardCreate, AwardUpdate, AwardResponse,
        PaperBase, PaperCreate, PaperUpdate, PaperResponse,
        InfoChangeRequestBase, InfoChangeRequestCreate, InfoChangeRequestUpdate, InfoChangeRequestResponse,
        ArrearsStatistics, StatisticsSummary, StudentListResponse, PaymentListResponse,
        PaginatedResponse, StudentQuery
    )
    print("   ✓ schemas.schemas 导入成功")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"schemas.schemas: {e}")

# 测试 2: 导入 database
try:
    print("\n[2/6] 导入 database...")
    from database.database import Base, engine, SessionLocal, get_db
    print("   ✓ database.database 导入成功")
    
    from database import models
    print("   ✓ database.models 导入成功")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"database: {e}")

# 测试 3: 导入 utils
try:
    print("\n[3/6] 导入 utils...")
    from utils.auth import (
        verify_password, get_password_hash, create_access_token,
        get_current_user, get_current_active_user, require_role
    )
    print("   ✓ utils.auth 导入成功")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"utils.auth: {e}")

# 测试 4: 导入 routers
try:
    print("\n[4/6] 导入 routers...")
    from routers import auth
    print("   ✓ routers.auth 导入成功")
    
    from routers import students
    print("   ✓ routers.students 导入成功")
    
    from routers import payments
    print("   ✓ routers.payments 导入成功")
    
    from routers import profile
    print("   ✓ routers.profile 导入成功")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"routers: {e}")

# 测试 5: 导入 main
try:
    print("\n[5/6] 导入 main...")
    import main
    print("   ✓ main 导入成功")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"main: {e}")

# 测试 6: 测试密码哈希
try:
    print("\n[6/6] 测试密码哈希功能...")
    from utils.auth import get_password_hash, verify_password
    test_pwd = "test123"
    hashed = get_password_hash(test_pwd)
    assert verify_password(test_pwd, hashed) == True
    assert verify_password("wrong", hashed) == False
    print("   ✓ 密码哈希功能正常")
except Exception as e:
    print(f"   ✗ 错误: {type(e).__name__}: {e}")
    errors.append(f"password hash: {e}")

print("\n" + "=" * 60)
if errors:
    print(f"✗ 发现 {len(errors)} 个错误:")
    for i, err in enumerate(errors, 1):
        print(f"  {i}. {err}")
    sys.exit(1)
else:
    print("✓ 所有导入测试通过！")
    print("=" * 60)
    sys.exit(0)
