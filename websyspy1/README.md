# 研究生管理系统

基于 Python + FastAPI + SQLite 的研究生招生管理系统，支持PC端(Vue)和移动端(uniapp)。

## 📋 功能特性

### 招生管理
- 招生目录编制
- 硕士/博士研究生报名管理
- 初试成绩管理
- 复试管理
- 推免管理（夏令营、内推、外推）
- 预调剂管理
- 调剂管理
- 录取管理
- 数据导出
- 专业目录及自命题设置
- 导师宣传

### 学生端功能
- 招生信息查询
- 导师风采简介
- 初试/复试成绩查询
- 录取状态查询
- 院系/专业/导师信息查询
- 通知公告查看
- 在线问答

## 🏗️ 技术栈

### 后端
- **Python 3.8+**
- **FastAPI** - Web框架
- **SQLAlchemy** - ORM
- **SQLite** - 数据库
- **Pydantic** - 数据验证
- **JWT** - 身份认证
- **Passlib** - 密码加密

### PC前端
- **Vue 3** - 前端框架
- **Vite** - 构建工具
- **Vue Router** - 路由管理
- **Pinia** - 状态管理
- **Element Plus** - UI组件库
- **Axios** - HTTP请求

### 移动端
- **UniApp** - 跨端框架
- **Vue 3** - 前端框架
- **微信小程序/APP/H5** - 多端支持

## 📁 项目结构

```
websyspy1/
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── api/               # API路由
│   │   │   ├── __init__.py
│   │   │   ├── auth.py       # 认证接口
│   │   │   ├── admin.py      # 管理员接口
│   │   │   ├── student.py    # 学生接口
│   │   │   └── public.py     # 公开接口
│   │   ├── core/             # 核心模块
│   │   │   ├── __init__.py
│   │   │   ├── config.py     # 配置
│   │   │   └── security.py   # 安全相关
│   │   ├── crud/             # CRUD操作
│   │   │   ├── __init__.py
│   │   │   └── crud.py
│   │   ├── db/               # 数据库
│   │   │   ├── __init__.py
│   │   │   └── database.py
│   │   ├── models/           # 数据模型
│   │   │   ├── __init__.py
│   │   │   └── models.py
│   │   ├── schemas/          # Pydantic模式
│   │   │   ├── __init__.py
│   │   │   └── schemas.py
│   │   └── main.py           # 入口文件
│   ├── init_data.py          # 测试数据初始化
│   └── requirements.txt      # Python依赖
├── frontend-pc/              # PC前端项目
│   ├── src/
│   │   ├── api/              # API封装
│   │   ├── layouts/          # 布局组件
│   │   ├── router/           # 路由配置
│   │   ├── store/            # 状态管理
│   │   ├── utils/            # 工具函数
│   │   ├── views/            # 页面组件
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── frontend-mobile/          # 移动端项目
│   ├── pages/                # 页面
│   ├── utils/                # 工具函数
│   ├── static/               # 静态资源
│   ├── App.vue
│   ├── main.js
│   ├── pages.json
│   └── manifest.json
├── start_backend.bat         # 后端启动脚本
└── start_frontend_pc.bat     # PC前端启动脚本
```

## 🚀 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+

### 启动后端服务

**Windows用户：**
双击运行 `start_backend.bat`

**手动启动：**
```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 初始化测试数据
python init_data.py

# 启动服务
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

后端服务启动后，访问：
- API服务：http://localhost:8000
- Swagger文档：http://localhost:8000/docs
- ReDoc文档：http://localhost:8000/redoc

### 启动PC前端

**Windows用户：**
双击运行 `start_frontend_pc.bat`

**手动启动：**
```bash
cd frontend-pc

# 安装依赖
npm install

# 启动开发服务
npm run dev
```

PC前端启动后，访问：http://localhost:5173

### 移动端运行
使用 HBuilderX 打开 `frontend-mobile` 目录，选择运行到：
- 浏览器
- 微信开发者工具
- 手机模拟器

## 👥 测试账号

系统初始化后，可以使用以下测试账号：

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 系统管理员，拥有所有权限 |
| 学生 | student1 | student123 | 测试学生账号 |

## 📊 数据库设计

主要数据表：

- **users** - 用户表（管理员、学生、导师）
- **departments** - 院系表
- **majors** - 专业表
- **tutors** - 导师表
- **students** - 学生信息表
- **admission_plans** - 招生计划表
- **applications** - 报名表
- **exam_scores** - 考试成绩表
- **retests** - 复试表
- **recommendations** - 推免表
- **adjustments** - 调剂表
- **enrollments** - 录取表
- **notices** - 通知公告表
- **faqs** - 在线问答表
- **exam_subjects** - 考试科目表

## 🔧 API接口说明

### 认证接口
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/register` - 用户注册
- `GET /api/auth/me` - 获取当前用户信息

### 公开接口
- `GET /api/public/departments` - 获取院系列表
- `GET /api/public/majors` - 获取专业列表
- `GET /api/public/tutors` - 获取导师列表
- `GET /api/public/notices` - 获取通知公告
- `GET /api/public/admission-plans` - 获取招生计划

### 学生接口
- `GET /api/student/profile` - 获取个人信息
- `PUT /api/student/profile` - 更新个人信息
- `GET /api/student/scores` - 查询成绩
- `GET /api/student/application` - 获取报名信息
- `POST /api/student/application` - 提交报名
- `GET /api/student/faq` - 获取我的问答
- `POST /api/student/faq` - 提交问题

### 管理员接口
- `GET /api/admin/users` - 用户管理
- `GET /api/admin/students` - 学生管理
- `GET /api/admin/applications` - 报名审核
- `GET /api/admin/scores` - 成绩管理
- `GET /api/admin/enrollments` - 录取管理
- `GET /api/admin/notices` - 通知管理
- `GET /api/admin/faq` - 问答管理

## 📱 移动端页面

- `/pages/login/login` - 登录页
- `/pages/index/index` - 首页
- `/pages/notice/notice` - 通知公告
- `/pages/tutor/tutor` - 导师风采
- `/pages/admission/admission` - 招生信息
- `/pages/application/application` - 报名申请
- `/pages/score/score` - 成绩查询
- `/pages/faq/faq` - 在线问答
- `/pages/mine/mine` - 个人中心

## 💡 开发说明

### 后端开发
- 所有API路由在 `app/api/` 目录下
- 数据模型在 `app/models/models.py` 中定义
- Pydantic模式在 `app/schemas/schemas.py` 中定义
- CRUD操作在 `app/crud/crud.py` 中实现

### PC前端开发
- 页面组件在 `src/views/` 目录
- 路由配置在 `src/router/index.js`
- API封装在 `src/api/` 目录
- 状态管理在 `src/store/` 目录

### 移动端开发
- 页面在 `pages/` 目录
- 路由配置在 `pages.json`
- API封装在 `utils/request.js`

## 📄 许可证

MIT License
