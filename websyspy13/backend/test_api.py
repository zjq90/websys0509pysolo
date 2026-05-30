import urllib.request
import json
import sys

BASE_URL = "http://localhost:8002/api"

def test_endpoint(url, method="GET", data=None, description=""):
    print(f"\n{'='*60}")
    print(f"测试: {description}")
    print(f"URL: {method} {url}")
    try:
        if data:
            req_data = json.dumps(data).encode()
            req = urllib.request.Request(url, data=req_data, 
                headers={'Content-Type': 'application/json'}, method=method)
        else:
            req = urllib.request.Request(url, method=method)
        resp = urllib.request.urlopen(req)
        result = json.loads(resp.read())
        print(f"状态: 成功 (HTTP {resp.status})")
        return result
    except Exception as e:
        print(f"状态: 失败 - {e}")
        return None

# 1. 登录测试
print("=" * 60)
print("博士后进出站管理系统 - API功能测试")
print("=" * 60)

result = test_endpoint(f"{BASE_URL}/auth/login", "POST", 
    {"username": "admin", "password": "123456"}, "管理员登录")
if result:
    admin_uid = result["user"]["id"]
    print(f"用户: {result['user']['real_name']} (ID: {admin_uid}, 角色: {result['user']['role']})")

# 2. 博士后登录测试
result = test_endpoint(f"{BASE_URL}/auth/login", "POST",
    {"username": "zhangwei", "password": "123456"}, "博士后登录")
if result:
    postdoc_uid = result["user"]["id"]
    print(f"用户: {result['user']['real_name']} (ID: {postdoc_uid}, 角色: {result['user']['role']})")

# 3. 健康检查
test_endpoint(f"{BASE_URL}/health", description="健康检查")

# 4. 获取用户列表
result = test_endpoint(f"{BASE_URL}/auth/users", description="获取用户列表")
if result:
    print(f"用户总数: {len(result)}")

# 5. 获取博士后资料
result = test_endpoint(f"{BASE_URL}/profile/{postdoc_uid}", description="获取博士后基本资料")

# 6. 获取博士后名单
result = test_endpoint(f"{BASE_URL}/statistics/postdoc-list?page_size=10", description="获取博士后名单")
if result:
    print(f"总数: {result['total']}")
    for item in result['items'][:3]:
        print(f"  - {item.get('real_name')} | {item.get('department')} | {item.get('station_status')}")

# 7. 获取进出站申请
result = test_endpoint(f"{BASE_URL}/applications/?page_size=10", description="获取进出站申请列表")
if result:
    print(f"总数: {result['total']}")
    for item in result['items'][:3]:
        print(f"  - {item.get('real_name')} | {item.get('application_type')} | {item.get('status')}")

# 8. 获取统计概览
result = test_endpoint(f"{BASE_URL}/statistics/overview", description="获取统计概览")
if result:
    print(f"  总数: {result['total']}, 在站: {result['in_station']}, 已出站: {result['out_station']}")

# 9. 维度分析 - 按科室
result = test_endpoint(f"{BASE_URL}/statistics/dimension-analysis?dimension=department", description="科室维度分析")
if result:
    print(f"维度: {result['dimension']}")
    for d in result['data']:
        print(f"  {d['name']}: {d['value']}人")

# 10. 维度分析 - 按在站状态
result = test_endpoint(f"{BASE_URL}/statistics/dimension-analysis?dimension=station_status", description="在站状态分析")
if result:
    print(f"维度: {result['dimension']}")
    for d in result['data']:
        print(f"  {d['name']}: {d['value']}人")

# 11. 时间维度分析
result = test_endpoint(f"{BASE_URL}/statistics/time-analysis?time_range=3years", description="时间维度分析(近3年)")
if result:
    print(f"维度: {result['dimension']}")
    for d in result['data']:
        print(f"  {d['name']}: {d['value']}人")

# 12. 出站条件检查
result = test_endpoint(f"{BASE_URL}/exit-requirements/check/{postdoc_uid}", description=f"博士后出站条件检查")
if result:
    print(f"是否达标: {result['qualified']}")
    print(f"提示: {result['message']}")
    for d in result['details']:
        status = "✓" if d['is_qualified'] else "✗"
        print(f"  {status} {d['requirement_name']}: {d['completed_count']}/{d['min_count']}")

# 13. 获取出站条件列表
result = test_endpoint(f"{BASE_URL}/exit-requirements/", description="获取出站条件列表")
if result:
    print(f"条件数量: {len(result)}")
    for r in result:
        print(f"  - {r['name']} (类型: {r['requirement_type']}, 最低: {r['min_count']})")

# 14. 获取考核设置
result = test_endpoint(f"{BASE_URL}/assessments/settings", description="获取考核设置")
if result:
    print(f"设置数量: {len(result)}")
    for r in result:
        atype = {'opening':'开题','midterm':'中期考核','exit':'出站考核'}[r['assessment_type']]
        print(f"  - {atype}: {r['preset_date']} (持续{str(r['duration_days'])}天)")

# 15. 获取报到须知
result = test_endpoint(f"{BASE_URL}/checkin/notices/active", description="获取报到须知")
if result:
    print(f"须知数量: {len(result)}")
    for r in result:
        print(f"  - {r['title']}")

# 16. 科室报到统计
result = test_endpoint(f"{BASE_URL}/checkin/department-summary", description="科室报到统计")
if result:
    print(f"总在站: {result['total_postdocs']}, 已报到: {result['total_checked_in']}")
    for d in result['departments']:
        print(f"  {d['department']}: {d['checkin_count']}人")

# 17. 考核记录
result = test_endpoint(f"{BASE_URL}/assessments/records?page_size=5", description="获取考核记录")
if result:
    print(f"总数: {result['total']}")
    for item in result['items'][:3]:
        atype = {'opening':'开题','midterm':'中期考核','exit':'出站考核'}[item['assessment_type']]
        print(f"  - {item.get('real_name')} | {atype} | {item.get('status')}")

# 18. 留学经历
result = test_endpoint(f"{BASE_URL}/profile/{postdoc_uid}/study-abroad", description="获取留学经历")
if result:
    print(f"记录数量: {len(result)}")
    for r in result:
        print(f"  - {r['country']} {r['university']}")

# 19. 学习经历
result = test_endpoint(f"{BASE_URL}/profile/{postdoc_uid}/education", description="获取学习经历")
if result:
    print(f"记录数量: {len(result)}")
    for r in result:
        degree = {'bachelor':'学士','master':'硕士','doctor':'博士'}[r['degree']] if r['degree'] in {'bachelor','master','doctor'} else r['degree']
        print(f"  - {r['school']} {r['major']} ({degree})")

# 20. 科研项目
result = test_endpoint(f"{BASE_URL}/profile/{postdoc_uid}/research-projects", description="获取科研项目")
if result:
    print(f"记录数量: {len(result)}")
    for r in result:
        ptype = {'national':'国家级','provincial':'省部级'}[r['project_type']] if r['project_type'] in {'national','provincial'} else r['project_type']
        pstatus = "进行中" if r['status'] == 'ongoing' else "已完成"
        print(f"  - {r['project_name']} ({ptype} - {pstatus}, {str(r['funding'])}万)")

print("\n" + "=" * 60)
print("所有API测试完成！")
print("=" * 60)
