
# 研究生后台管理系统

## 技术栈

### 后端
- Python 3.9+
- FastAPI
- SQLite
- SQLAlchemy
- dbfread / dbf (DBF文件处理)

### 前端
- Vue 3
- Vite
- Element Plus
- Vue Router
- Pinia
- Axios

## 项目结构

```
websyspy10/
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   ├── schemas/        # Pydantic模式
│   │   └── services/       # 业务逻辑
│   ├── init_db.py          # 数据库初始化脚本
│   ├── requirements.txt    # 依赖包
│   └── README.md
└── frontend/               # 前端项目
    ├── src/
    │   ├── api/            # API请求
    │   ├── components/     # 公共组件
    │   ├── views/          # 页面组件
    │   ├── router/         # 路由配置
    │   ├── store/          # 状态管理
    │   └── utils/          # 工具函数
    ├── index.html
    ├── vite.config.js
    └── package.json
```

## 功能特性

### 1. 学生信息管理
- 学生信息的增删改查
- 支持按学号、姓名、学生类型等筛选
- 支持批量导入导出（DBF格式）
- 支持自定义导入导出字段

### 2. 操作日志管理
- 记录所有用户操作
- 记录操作人、操作类型、操作时间、IP地址
- 支持按条件查询操作日志

### 3. 用户管理
- 用户的增删改查
- 支持管理员和普通用户角色
- 支持禁用/启用用户

### 4. DBF数据导入导出
- 高性能DBF文件处理
- 支持自定义字段映射
- 导入导出记录跟踪

## 快速开始

### 后端启动

1. 进入后端目录
```bash
cd backend
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 初始化数据库
```bash
python init_db.py
```

4. 启动服务
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

API文档地址：http://localhost:8000/docs

### 前端启动

1. 进入前端目录
```bash
cd frontend
```

2. 安装依赖
```bash
npm install
```

3. 启动开发服务器
```bash
npm run serve
```

前端服务将在 http://localhost:3000 启动

## 默认账号

- 管理员: admin / admin123
- 教师: teacher / teacher123

## API接口

### 认证接口
- `POST /api/v1/auth/login` - 用户登录
- `GET /api/v1/auth/me` - 获取当前用户信息

### 学生接口
- `GET /api/v1/students` - 获取学生列表
- `GET /api/v1/students/{id}` - 获取学生详情
- `POST /api/v1/students` - 新增学生
- `PUT /api/v1/students/{id}` - 更新学生
- `DELETE /api/v1/students/{id}` - 删除学生
- `POST /api/v1/students/import/dbf` - 导入DBF文件
- `POST /api/v1/students/export/dbf` - 导出DBF文件
- `GET /api/v1/students/download/{filename}` - 下载导出文件

### 用户接口
- `GET /api/v1/users` - 获取用户列表
- `GET /api/v1/users/{id}` - 获取用户详情
- `POST /api/v1/users` - 新增用户
- `PUT /api/v1/users/{id}` - 更新用户
- `DELETE /api/v1/users/{id}` - 删除用户

### 操作日志接口
- `GET /api/v1/operation-logs` - 获取操作日志列表

## 数据库表说明

### departments - 院系表
- id: 主键
- name: 院系名称
- code: 院系编号
- description: 描述
- created_at: 创建时间
- updated_at: 更新时间

### users - 用户表
- id: 主键
- username: 用户名
- password_hash: 密码哈希
- real_name: 真实姓名
- employee_id: 工号
- department_id: 所属院系ID
- role: 角色 (admin/teacher/student)
- phone: 联系电话
- email: 邮箱
- is_active: 是否激活
- created_at: 创建时间
- updated_at: 更新时间

### students - 学生表
- id: 主键
- student_id: 学号
- name: 姓名
- gender: 性别
- birthday: 出生日期
- id_card: 身份证号
- department_id: 院系ID
- major: 专业
- student_type: 学生类型 (硕士/博士/同等学力)
- enrollment_date: 入学日期
- graduation_date: 毕业日期
- degree: 学位
- education_level: 学历
- status: 状态 (在读/休学/毕业)
- tutor: 导师
- phone: 联系电话
- email: 邮箱
- address: 地址
- political_status: 政治面貌
- nationality: 国籍
- native_place: 籍贯
- marital_status: 婚姻状况
- company: 工作单位
- info_completed: 信息是否完善
- extra_fields: 扩展字段(JSON)
- created_at: 创建时间
- updated_at: 更新时间

### operation_logs - 操作日志表
- id: 主键
- operator_id: 操作人ID
- operator_name: 操作人姓名
- operator_employee_id: 操作人编号
- operator_department: 操作人院系
- operation_type: 操作类型
- operation_keyword: 操作关键字
- operation_detail: 操作详情
- ip_address: IP地址
- login_location: 登录地点
- operation_time: 操作时间

## 注意事项

1. 确保Python版本 >= 3.9
2. 确保Node.js版本 >= 16
3. DBF文件导入导出功能需要安装dbfread和dbf库
4. 生产环境请修改SECRET_KEY配置
5. 请定期备份SQLite数据库文件
