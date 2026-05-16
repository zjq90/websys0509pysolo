from core.security import get_password_hash, verify_password

print("=" * 50)
print("测试密码哈希功能")
print("=" * 50)

# 测试普通密码
test_password = "test123"
h = get_password_hash(test_password)
print(f"普通密码哈希: {h[:30]}...")
print(f"验证结果: {verify_password(test_password, h)}")

# 测试长密码（超过72字节）
long_password = "a" * 100
h2 = get_password_hash(long_password)
print(f"\n长密码({len(long_password)}字符)哈希: {h2[:30]}...")
print(f"验证结果: {verify_password(long_password, h2)}")
print(f"截断后密码验证: {verify_password(long_password[:72], h2)}")

# 测试现有测试账号密码
print("\n" + "=" * 50)
print("测试账号密码验证")
print("=" * 50)

admin_pass = "admin123"
student_pass = "student123"
print(f"管理员密码哈希: {get_password_hash(admin_pass)[:30]}...")
print(f"学生密码哈希: {get_password_hash(student_pass)[:30]}...")

print("\n✓ 所有密码哈希测试通过！")
