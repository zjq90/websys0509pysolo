# 研究生培养管理系统

基于 FastAPI + Vue3 + SQLite 的研究生培养管理系统，支持学生端和管理端功能。

## 功能特性

### 培养管理
- 各院系制定研究生培养方案
- 学生根据培养方案制定个人培养计划
- 学生上课、成绩、导师评价管理

### 联合培养
- 与联合培养单位对接教务数据
- 学生在联合培养单位上课并登记成绩
- 成绩数据自动上传院方系统

### 论文管理
- 论文开题报告提交与审核
- 中期检查管理

## 技术栈

### 后端
- **FastAPI**: 高性能 Web 框架
- **SQLAlchemy**: ORM 框架
- **SQLite**: 轻量级数据库
- **Pydantic**: 数据验证
- **python-jose**: JWT 认证
- **passlib**: 密码加密

### 前端 (PC 端)
- **Vue 3**: 渐进式 JavaScript 框架
- **Vite**: 下一代前端构建工具
- **Element Plus**: UI 组件库
- **Vue Router**: 路由管理
- **Pinia**: 状态管理
- **Axios**: HTTP 客户端

### 手机端 (待开发)
- **UniApp**: 跨平台应用框架

## 项目结构

```
websyspy3/
├── backend/                    # 后端项目
│   ├── main.py                # FastAPI 主入口
│   ├── models.py              # 数据模型
│   ├── schemas.py             # Pydantic 模式
│   ├── database.py            # 数据库配置
│   ├── security.py            # 安全认证
│   ├── init_data.py           # 测试数据初始化
│   ├── requirements.txt       # Python 依赖
│   ├── .env                   # 环境变量
│   └── routers/               # API 路由
│       ├── __init__.py
│       ├── auth.py            # 认证相关
│       ├── department.py      # 院系管理
│       ├── student.py         # 学生管理
│       ├── course.py          # 课程管理
│       ├── training_program.py # 培养方案
│       ├── personal_plan.py   # 个人培养计划
│       ├── grade.py           # 成绩管理
│       ├── thesis.py          # 论文管理
│       ├── joint_training.py  # 联合培养
│       └── evaluation.py      # 导师评价
├── frontend/                   # 前端项目 (PC端)
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── main.js
│       ├── App.vue
│       ├── router/index.js
│       ├── stores/
│       ├── utils/
│       └── views/             # 页面组件
├── mobile/                     # 手机端 (待开发)
└── README.md
```

## 快速开始

### 1. 后端启动

```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 初始化数据库和测试数据
python init_data.py

# 启动服务
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务启动后，访问以下地址：
- API 文档: http://localhost:8000/docs
- ReDoc 文档: http://localhost:8000/redoc

### 2. 前端 (PC端) 启动

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务启动后，访问 http://localhost:3000

### 3. 手机端 (UniApp) 启动

#### H5端运行

```bash
cd mobile

# 安装依赖
npm install

# 启动开发服务器
npm run dev:h5
```

H5端服务启动后，访问 http://localhost:3001

#### 微信小程序运行

```bash
cd mobile

# 安装依赖
npm install

# 编译为微信小程序
npm run dev:mp-weixin
```

使用微信开发者工具打开 `mobile/dist/dev/mp-weixin` 目录

#### APP端运行

```bash
cd mobile

# 安装依赖
npm install

# 编译为APP
npm run dev:app
```

使用HBuilderX运行到手机或模拟器

## 测试账号

系统初始化后包含以下测试账号：

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | 123456 | 系统管理员，拥有所有权限 |
| 导师 | teacher001 | 123456 | 张教授，计算机学院 |
| 导师 | teacher002 | 123456 | 李教授，电子信息学院 |
| 学生 | student001~student005 | 123456 | 5名测试学生 |

## 数据库设计

### 主要数据表

1. **users**: 用户表，存储所有用户的登录信息
2. **departments**: 院系表
3. **teachers**: 教师/导师信息表
4. **students**: 学生信息表
5. **courses**: 课程表
6. **training_programs**: 培养方案表
7. **training_program_courses**: 培养方案课程关联表
8. **personal_plans**: 个人培养计划表
9. **personal_plan_courses**: 个人培养计划课程关联表
10. **grades**: 成绩表
11. **theses**: 论文表
12. **joint_training_units**: 联合培养单位表
13. **evaluations**: 导师评价表

## API 接口

### 认证相关
- `POST /api/auth/login`: 用户登录
- `POST /api/auth/register`: 用户注册
- `GET /api/auth/me`: 获取当前用户信息

### 院系管理
- `GET /api/departments`: 获取院系列表
- `POST /api/departments`: 创建院系
- `PUT /api/departments/{id}`: 更新院系
- `DELETE /api/departments/{id}`: 删除院系

### 学生管理
- `GET /api/students`: 获取学生列表
- `POST /api/students`: 创建学生
- `GET /api/students/{id}`: 获取学生详情
- `PUT /api/students/{id}`: 更新学生信息

### 课程管理
- `GET /api/courses`: 获取课程列表
- `POST /api/courses`: 创建课程
- `PUT /api/courses/{id}`: 更新课程
- `DELETE /api/courses/{id}`: 删除课程

### 培养方案
- `GET /api/training-programs`: 获取培养方案列表
- `POST /api/training-programs`: 创建培养方案
- `POST /api/training-programs/{id}/courses`: 添加课程到培养方案

### 个人培养计划
- `GET /api/personal-plans`: 获取个人培养计划列表
- `POST /api/personal-plans/{id}/submit`: 提交培养计划
- `POST /api/personal-plans/{id}/approve`: 审核培养计划

### 成绩管理
- `GET /api/grades`: 获取成绩列表
- `POST /api/grades`: 创建成绩
- `POST /api/grades/{id}/publish`: 发布成绩
- `GET /api/grades/my-grades`: 学生查看自己的成绩

### 论文管理
- `GET /api/theses`: 获取论文列表
- `PUT /api/theses/{id}/proposal`: 提交开题报告
- `POST /api/theses/{id}/proposal/approve`: 审核开题报告

### 联合培养
- `GET /api/joint-training/units`: 获取联合培养单位
- `POST /api/joint-training/grades/sync`: 同步联合培养单位成绩

### 导师评价
- `GET /api/evaluations`: 获取评价列表
- `POST /api/evaluations`: 创建评价

## 功能说明

### 培养管理流程
1. 院系管理员创建培养方案，设置必修和选修课程
2. 学生登录系统，根据培养方案制定个人培养计划
3. 学生提交个人培养计划，导师审核
4. 学生选课、上课，教师录入成绩
5. 导师对学生进行阶段性评价

### 联合培养流程
1. 系统管理员维护联合培养单位信息
2. 学生在联合培养单位选课、上课
3. 联合培养单位通过 API 或手动方式同步成绩到系统
4. 系统自动记录联合培养成绩并标记来源

### 论文管理流程
1. 学生提交论文开题报告
2. 导师审核开题报告，给出意见
3. 通过开题后，学生提交中期检查报告
4. 导师审核中期检查
5. 论文完成后提交答辩

## 开发说明

### 后端开发
- 使用 Python 3.8+
- 遵循 PEP 8 编码规范
- 所有 API 都有详细的 OpenAPI 文档
- 使用 SQLAlchemy ORM 进行数据库操作

### 前端开发
- 使用 Vue 3 Composition API
- 使用 Element Plus 组件库
- 使用 Pinia 进行状态管理
- 响应式设计，支持各种屏幕尺寸

## 许可证

MIT License
