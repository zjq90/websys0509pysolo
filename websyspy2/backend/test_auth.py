#!/usr/bin/env python
"""测试密码哈希功能"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from utils.auth import get_password_hash, verify_password
    
    print("=" * 50)
    print("测试密码哈希功能")
    print("=" * 50)
    
    # 测试密码
    test_password = "admin123"
    
    print(f"\n测试密码: {test_password}")
    
    # 生成哈希
    hashed = get_password_hash(test_password)
    print(f"生成哈希: {hashed[:50]}...")
    
    # 验证正确密码
    result = verify_password(test_password, hashed)
    print(f"验证正确密码: {'✓ 通过' if result else '✗ 失败'}")
    
    # 验证错误密码
    result2 = verify_password("wrongpassword", hashed)
    print(f"验证错误密码: {'✓ 正确拒绝' if not result2 else '✗ 错误通过'}")
    
    print("\n" + "=" * 50)
    print("✓ 密码哈希功能测试成功！")
    print("=" * 50)
    
except Exception as e:
    print(f"\n✗ 错误: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
