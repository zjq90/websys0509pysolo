# 研究生管理系统

一个功能完整的研究生管理系统，包含后端API、前端Web应用和移动端应用。

## 技术栈

### 后端
- Python 3.8+
- FastAPI - Web框架
- SQLAlchemy - ORM框架
- SQLite - 数据库
- JWT - 身份认证

### 前端 (PC端)
- Vue 3
- Element Plus - UI组件库
- Vue Router - 路由管理
- Axios - HTTP客户端

### 移动端 (uniapp)
- uniapp 框架
- uView UI 组件库

## 项目结构

```
websyspy6/
├── backend/                 # 后端项目
│   ├── api/                 # API路由
│   ├── core/                # 核心配置
│   │   ├── config.py        # 配置文件
│   │   └── security.py      # 安全认证
│   ├── database/            # 数据库相关
│   │   ├── models.py        # 数据模型
│   │   └── database.py      # 数据库连接
│   ├── routers/             # 路由模块
│   │   ├── auth.py          # 认证路由
│   │   ├── scholarship.py   # 奖助管理
│   │   ├── assistant.py     # 助理管理
│   │   ├── political.py     # 政治面貌
│   │   ├── loan.py          # 助学贷款
│   │   └── leave.py         # 请假管理
│   ├── schemas/             # Pydantic模型
│   ├── main.py              # 主入口文件
│   ├── requirements.txt     # 依赖列表
│   └── init_test_data.py    # 测试数据初始化
├── frontend/                # 前端项目 (Vue)
│   ├── src/
│   │   ├── views/           # 页面组件
│   │   ├── router/          # 路由配置
│   │   ├── store/           # 状态管理
│   │   └── utils/           # 工具函数
│   └── package.json
└── uniapp/                  # 移动端项目 (uniapp)
```

## 功能模块

### 1. 奖助管理
- 奖学金类型管理（增删改查）
- 奖学金申请及审核
- 助学金类型管理
- 助学金申请及审核
- 证明打印功能

### 2. 助理管理
- 助管、兼职辅导员、助研岗位发布
- 学生申请助理岗位
- 学校审核申请
- 酬金发放管理

### 3. 政治面貌管理
- 学生政治面貌录入
- 政治面貌变更记录
- 政治面貌统计查询

### 4. 助学贷款管理
- 贷款申请开放时间设置
- 学生在线提交贷款申请
- 申请状态查询
- 管理员审核管理
- 申请数据导出

### 5. 请假销假管理
- 在线请假申请
- 请假审核流程
- 销假功能
- 请假统计查询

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

3. 初始化数据库和测试数据
```bash
python init_test_data.py
```

4. 启动后端服务
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务启动后，可以访问：
- API文档: http://localhost:8000/docs
- ReDoc文档: http://localhost:8000/redoc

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

前端服务启动后访问: http://localhost:3000

## 测试账号

### 管理员账号
- 用户名: admin
- 密码: admin123

### 学生账号
- 用户名: student1 - student5
- 密码: student123

## API接口说明

### 认证接口
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/register/student` - 学生注册
- `POST /api/auth/register/admin` - 管理员注册
- `GET /api/auth/me` - 获取当前用户信息

### 奖助管理接口
- `GET/POST /api/scholarship/types` - 奖学金类型
- `GET/POST /api/scholarship/applications` - 奖学金申请
- `PUT /api/scholarship/applications/{id}/review` - 审核奖学金

### 其他模块接口
类似的RESTful接口设计，详细请查看API文档 (http://localhost:8000/docs)

## 数据库表

- users - 用户表
- students - 学生信息表
- admins - 管理员信息表
- scholarship_types - 奖学金类型表
- scholarship_applications - 奖学金申请表
- stipend_types - 助学金类型表
- stipend_applications - 助学金申请表
- assistant_positions - 助理岗位表
- assistant_applications - 助理申请表
- political_status_changes - 政治面貌变更记录表
- loan_configs - 助学贷款配置表
- loan_applications - 助学贷款申请表
- leave_applications - 请假申请表

## 注意事项

1. 本项目使用SQLite数据库，适合开发和测试环境
2. 生产环境建议使用MySQL或PostgreSQL
3. JWT密钥请在生产环境中更换为安全的随机字符串
4. 密码使用bcrypt加密存储

## 许可证

MIT License
