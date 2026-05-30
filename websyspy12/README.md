# 博士后招录管理系统

## 项目简介

本系统是一个完整的博士后招录管理功能模块，采用前后端分离架构，支持管理员、导师、学生三种角色，实现了从导师资格申请、招录计划制定、学生报名到审批流程的全流程管理。

## 技术栈

### 后端
- **Python 3.8+**
- **FastAPI** - 高性能Web框架
- **SQLAlchemy** - ORM框架
- **SQLite** - 数据库
- **Pydantic** - 数据验证
- **JWT** - 身份认证
- **bcrypt** - 密码加密

### 前端
- **Vue 3** - 渐进式JavaScript框架
- **Vue Router** - 路由管理
- **Pinia** - 状态管理
- **Element Plus** - UI组件库
- **Axios** - HTTP客户端
- **Vite** - 构建工具
- **SCSS** - CSS预处理器

## 功能特性

### 1. 管理员端
- ✅ 招录设置管理（开放时间段、申请时间段设置）
- ✅ 用户管理（增删改查、角色分配）
- ✅ 导师资格审批（支持批量审批、退回、拒绝）
- ✅ 导师招录申请审批
- ✅ 招录计划管理（创建、编辑、复制、删除、发布）
- ✅ 导师库管理
- ✅ 报名申请管理（查看、审批、批量操作、导入导出）
- ✅ 审批流程管理（自定义审批阶段）
- ✅ 通知系统（审批结果通知）
- ✅ 招录门户发布管理

### 2. 导师端
- ✅ 个人资料管理
- ✅ 博士后导师资格申请（填写科室、学科、研究方向等）
- ✅ 博士后招录申请（填写招收名额、科研项目、招录要求等）
- ✅ 申请记录查看（按类型、状态、年份筛选）
- ✅ 报名学生查看与面试管理
- ✅ 通知消息中心

### 3. 学生端
- ✅ 个人资料管理
- ✅ 报名申请提交（填写基本信息、上传附件）
- ✅ 我的申请查看（状态跟踪、审批进度）
- ✅ 附件材料管理（上传、预览、删除）
- ✅ 通知消息中心

### 4. 招录门户
- ✅ 招录计划浏览（按年份、类型、学科筛选）
- ✅ 招录详情查看（导师信息、研究方向、名额等）
- ✅ 在线报名入口
- ✅ 公开信息展示

## 数据库设计

系统包含以下核心数据表：

1. **users** - 用户表（管理员、导师、学生）
2. **advisor_profiles** - 导师个人资料表
3. **student_profiles** - 学生个人资料表
4. **recruitment_settings** - 招录设置表
5. **advisor_qualifications** - 导师资格申请表
6. **recruitment_applications** - 导师招录申请表
7. **recruitment_plans** - 招录计划表
8. **applications** - 学生报名申请表
9. **approval_records** - 审批记录表
10. **notifications** - 通知表
11. **attachments** - 附件表
12. **approval_flows** - 审批流程表
13. **advisor_library** - 导师库表

## 项目结构

```
websyspy12/
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI应用入口
│   │   ├── models.py          # SQLAlchemy数据模型
│   │   ├── database.py        # 数据库连接配置
│   │   ├── schemas.py         # Pydantic数据模型
│   │   ├── seed.py            # 测试数据生成脚本
│   │   ├── routers/           # API路由
│   │   │   ├── __init__.py
│   │   │   ├── auth.py        # 认证相关API
│   │   │   ├── admin.py       # 管理员端API
│   │   │   ├── advisor.py     # 导师端API
│   │   │   ├── student.py     # 学生端API
│   │   │   └── common.py      # 公共API
│   │   └── utils/             # 工具类
│   │       ├── __init__.py
│   │       └── security.py    # 安全相关工具
│   ├── requirements.txt       # Python依赖
│   └── postdoctoral.db        # SQLite数据库文件（运行后生成）
│
├── frontend/                   # 前端项目
│   ├── src/
│   │   ├── main.js            # 应用入口
│   │   ├── App.vue            # 根组件
│   │   ├── api/               # API接口定义
│   │   │   └── index.js
│   │   ├── store/             # Pinia状态管理
│   │   │   └── index.js
│   │   ├── router/            # 路由配置
│   │   │   └── index.js
│   │   ├── styles/            # 全局样式
│   │   │   └── global.scss
│   │   └── views/             # 页面组件
│   │       ├── Login.vue
│   │       ├── NotFound.vue
│   │       ├── layout/        # 布局组件
│   │       │   ├── AdminLayout.vue
│   │       │   ├── AdvisorLayout.vue
│   │       │   └── StudentLayout.vue
│   │       ├── admin/         # 管理端页面
│   │       │   ├── Dashboard.vue
│   │       │   ├── Users.vue
│   │       │   ├── RecruitmentSettings.vue
│   │       │   ├── AdvisorQualifications.vue
│   │       │   ├── RecruitmentPlans.vue
│   │       │   └── Applications.vue
│   │       ├── advisor/       # 导师端页面
│   │       │   ├── Dashboard.vue
│   │       │   ├── Profile.vue
│   │       │   ├── Qualifications.vue
│   │       │   ├── Recruitments.vue
│   │       │   └── Applicants.vue
│   │       ├── student/       # 学生端页面
│   │       │   ├── Dashboard.vue
│   │       │   ├── Profile.vue
│   │       │   └── Applications.vue
│   │       └── portal/        # 招录门户页面
│   │           ├── Portal.vue
│   │           └── Apply.vue
│   ├── package.json           # Node.js依赖
│   ├── vite.config.js         # Vite配置
│   └── index.html
│
├── init_database.bat          # 数据库初始化脚本
├── start_backend.bat          # 后端启动脚本
├── start_frontend.bat         # 前端启动脚本
└── README.md                  # 项目说明文档
```

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+

### 1. 初始化数据库

双击运行 `init_database.bat`，或手动执行：

```bash
cd backend
del postdoctoral.db
py app/seed.py
```

### 2. 启动后端服务

双击运行 `start_backend.bat`，或手动执行：

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 `http://localhost:8000` 启动

API文档地址：`http://localhost:8000/docs`

### 3. 启动前端服务

双击运行 `start_frontend.bat`，或手动执行：

```bash
cd frontend
npm install
npm run dev
```

前端服务将在 `http://localhost:5173` 启动

### 4. 访问系统

打开浏览器访问 `http://localhost:5173`

## 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 导师 | advisor1 | advisor123 |
| 学生 | student1 | student123 |

## API接口说明

### 认证接口
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/logout` - 用户登出
- `GET /api/auth/me` - 获取当前用户信息

### 管理员接口
- `GET /api/admin/users` - 获取用户列表
- `POST /api/admin/users` - 创建用户
- `PUT /api/admin/users/{id}` - 更新用户
- `DELETE /api/admin/users/{id}` - 删除用户
- `GET /api/admin/recruitment-settings` - 获取招录设置
- `POST /api/admin/recruitment-settings` - 创建招录设置
- `GET /api/admin/advisor-qualifications` - 获取导师资格申请列表
- `POST /api/admin/advisor-qualifications/{id}/approve` - 审批通过
- `POST /api/admin/advisor-qualifications/{id}/reject` - 审批拒绝
- `POST /api/admin/advisor-qualifications/{id}/return` - 申请退回
- `POST /api/admin/advisor-qualifications/batch-approve` - 批量审批
- `GET /api/admin/recruitment-plans` - 获取招录计划列表
- `POST /api/admin/recruitment-plans` - 创建招录计划
- `POST /api/admin/recruitment-plans/{id}/publish` - 发布招录计划
- `GET /api/admin/applications` - 获取报名申请列表
- `POST /api/admin/applications/{id}/stage` - 更新审批阶段
- `POST /api/admin/applications/batch-approve` - 批量审批
- `POST /api/admin/applications/batch-export` - 批量导出

### 导师接口
- `GET /api/advisor/profile` - 获取个人资料
- `PUT /api/advisor/profile` - 更新个人资料
- `GET /api/advisor/qualifications` - 获取资格申请列表
- `POST /api/advisor/qualifications` - 提交资格申请
- `GET /api/advisor/recruitments` - 获取招录申请列表
- `POST /api/advisor/recruitments` - 提交招录申请
- `GET /api/advisor/applicants` - 获取我的申请人列表

### 学生接口
- `GET /api/student/profile` - 获取个人资料
- `PUT /api/student/profile` - 更新个人资料
- `GET /api/student/applications` - 获取我的申请列表
- `POST /api/student/applications` - 提交报名申请
- `GET /api/student/plans/{plan_id}/recruitments` - 获取计划的招录导师列表

### 公共接口
- `GET /api/common/public/plans` - 获取公开的招录计划
- `GET /api/common/notifications` - 获取通知列表
- `POST /api/common/upload` - 文件上传
- `GET /api/common/files/{id}` - 获取文件

## 审批流程

系统支持自定义审批流程，默认包含以下阶段：

1. **资料初审** - 管理员审核报名材料
2. **导师面试** - 导师对学生进行面试评估
3. **学院管理员审核** - 学院管理员最终审核
4. **预录用** - 发送预录用通知

每个阶段都有通过、拒绝、退回三种操作，支持审批意见填写。

## 通知系统

系统自动发送以下通知：

- 资格申请审批结果通知
- 招录申请审批结果通知
- 报名申请各阶段审批通知
- 预录用通知
- 系统公告通知

## 特色功能

1. **多角色权限控制** - 基于角色的访问控制，不同角色看到不同的功能菜单
2. **批量操作** - 支持批量审批、批量删除、批量导出
3. **文件上传** - 支持PDF、Word、图片等多种格式的附件上传
4. **数据筛选** - 支持按年份、类型、状态、关键词等多维度筛选
5. **时间控制** - 精确控制申请时间段和开放时间
6. **招录门户** - 公开展示招录信息，支持在线报名
7. **审批记录** - 完整记录每个申请的审批历史
8. **导师库** - 审批通过的导师自动进入导师库

## 开发说明

### 后端开发

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### 前端开发

```bash
cd frontend
npm install
npm run dev
```

### 构建生产版本

```bash
cd frontend
npm run build
```

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系系统管理员。
