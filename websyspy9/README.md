# 研究生后台管理系统

基于 FastAPI + SQLite + Vue 3 的研究生管理系统

## 技术栈

### 后端
- **FastAPI**: 高性能 Python Web 框架
- **SQLite**: 轻量级关系型数据库
- **SQLAlchemy**: ORM 框架
- **Pydantic**: 数据验证
- **JWT**: 身份认证
- **Passlib**: 密码加密

### 前端
- **Vue 3**: 渐进式 JavaScript 框架
- **Vue Router**: 路由管理
- **Pinia**: 状态管理
- **Element Plus**: UI 组件库
- **Axios**: HTTP 客户端

## 功能特性

### 1. 基础数据管理
- 学期管理：学期创建、编辑、删除，设置当前学期
- 教师管理：教师信息维护、密码查询
- 学生管理：学生信息维护、密码查询
- 教室管理：教室信息维护、设备管理
- 课程管理：课程创建、编辑、排课
- 系统模板：各类文档模板管理

### 2. 用户权限管理
- 角色-权限架构：灵活的权限分配机制
- 按角色配置不同权限组合
- 按职能部门限制使用范围
- 用户管理：创建、编辑、删除用户
- 角色管理：创建、编辑、删除角色
- 权限管理：权限树状结构展示和维护
- 部门管理：部门树状结构管理

### 3. 系统安全特性
- **管理员模拟登录**：无需知道用户密码，管理员可直接模拟用户登录
- **登录状态控制**：可单独控制每个用户是否允许登录
- **修改权限控制**：可控制每个用户是否允许修改数据
- JWT Token 认证
- 密码加密存储

### 4. 菜单自定义
- 菜单名称自定义
- 菜单位置自定义（侧边栏/顶部等）
- 菜单图标自定义
- 菜单排序自定义

## 项目结构

```
websyspy9/
├── backend/                 # 后端项目
│   ├── api/                # API 路由模块
│   │   ├── __init__.py
│   │   ├── auth.py         # 认证相关API
│   │   ├── users.py        # 用户管理API
│   │   ├── roles.py        # 角色管理API
│   │   ├── permissions.py   # 权限管理API
│   │   ├── departments.py   # 部门管理API
│   │   ├── menus.py        # 菜单管理API
│   │   ├── semesters.py     # 学期管理API
│   │   ├── teachers.py      # 教师管理API
│   │   ├── students.py      # 学生管理API
│   │   ├── classrooms.py    # 教室管理API
│   │   ├── courses.py       # 课程管理API
│   │   └── templates.py     # 系统模板API
│   ├── config/             # 配置文件
│   │   ├── settings.py     # 系统配置
│   │   └── database.py     # 数据库配置
│   ├── models/             # 数据模型
│   │   └── models.py       # 所有数据表模型
│   ├── schemas/            # Pydantic 模式
│   │   └── schemas.py      # 数据验证模型
│   ├── utils/              # 工具函数
│   │   └── security.py     # 安全相关工具
│   ├── main.py             # 应用入口
│   ├── init_data.py        # 测试数据初始化脚本
│   └── requirements.txt    # Python依赖
└── frontend/               # 前端项目
    ├── public/             # 静态资源
    ├── src/
    │   ├── api/            # API 接口封装
    │   ├── assets/         # 资源文件
    │   │   └── styles/     # 全局样式
    │   ├── components/     # 公共组件
    │   ├── stores/         # Pinia 状态管理
    │   │   └── user.js     # 用户状态
    │   ├── views/          # 页面组件
    │   │   ├── Login.vue   # 登录页
    │   │   ├── Layout.vue  # 布局页
    │   │   ├── Dashboard.vue  # 首页
    │   │   ├── system/     # 系统管理页面
    │   │   └── base/       # 基础数据页面
    │   ├── router/         # 路由配置
    │   │   └── index.js
    │   ├── utils/          # 工具函数
    │   │   └── request.js  # Axios 封装
    │   ├── App.vue         # 根组件
    │   └── main.js         # 入口文件
    └── package.json        # Node.js 依赖
```

## 快速开始

### 后端启动

1. 进入后端目录
```bash
cd backend
```

2. 创建虚拟环境（推荐）
```bash
python -m venv venv
# Windows
venv\Scripts\activate
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 初始化测试数据（可选）
```bash
python init_data.py
```

5. 启动后端服务
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

API 文档地址：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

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

前端服务将在 http://localhost:8080 启动

## 默认账号

系统初始化后提供以下测试账号：

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 超级管理员 | admin | admin123 | 拥有所有权限 |
| 教师 | T001-T004 | 123456 | 测试教师账号 |
| 学生 | S2024001等 | 123456 | 测试学生账号 |

## 数据库表结构

### 核心表
- **users**: 用户表 - 存储系统用户信息
- **roles**: 角色表 - 存储系统角色
- **permissions**: 权限表 - 存储权限（菜单/按钮/API）
- **role_permissions**: 角色权限关联表
- **departments**: 部门表 - 部门树状结构

### 业务表
- **semesters**: 学期表
- **teachers**: 教师表
- **students**: 学生表
- **classrooms**: 教室表
- **courses**: 课程表
- **menu_configs**: 菜单配置表
- **system_templates**: 系统模板表

## API 接口说明

### 认证相关
- `POST /api/v1/auth/login` - 用户登录
- `GET /api/v1/auth/me` - 获取当前用户信息
- `POST /api/v1/auth/impersonate/{user_id}` - 模拟用户登录
- `GET /api/v1/auth/permissions` - 获取用户权限列表

### 系统管理
- `/api/v1/users/*` - 用户管理接口
- `/api/v1/roles/*` - 角色管理接口
- `/api/v1/permissions/*` - 权限管理接口
- `/api/v1/departments/*` - 部门管理接口
- `/api/v1/menus/*` - 菜单管理接口

### 基础数据
- `/api/v1/semesters/*` - 学期管理接口
- `/api/v1/teachers/*` - 教师管理接口
- `/api/v1/students/*` - 学生管理接口
- `/api/v1/classrooms/*` - 教室管理接口
- `/api/v1/courses/*` - 课程管理接口
- `/api/v1/templates/*` - 系统模板接口

## 开发说明

### 后端开发
- 所有 API 路由都在 `backend/api/` 目录下
- 数据模型在 `backend/models/models.py`
- Pydantic 验证模型在 `backend/schemas/schemas.py`
- 数据库配置在 `backend/config/database.py`
- 安全工具在 `backend/utils/security.py`

### 前端开发
- 页面组件在 `frontend/src/views/` 目录下
- API 接口封装在 `frontend/src/api/` 目录下
- 全局状态在 `frontend/src/stores/` 目录下
- 路由配置在 `frontend/src/router/index.js`

## 安全特性

1. **密码安全**: 使用 bcrypt 加密存储密码
2. **JWT 认证**: 所有 API 需携带 Token 访问
3. **权限控制**: 基于角色的权限访问控制 (RBAC)
4. **CORS**: 支持跨域请求
5. **登录限制**: 可单独控制用户登录权限
6. **修改限制**: 可单独控制用户数据修改权限
7. **模拟登录**: 管理员可安全模拟用户登录

## 许可证

MIT License
