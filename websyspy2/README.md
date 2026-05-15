# 研究生学籍管理系统

一个功能完整的研究生学籍管理系统，包含后端API、PC前端管理后台和移动端应用。

## 技术栈

### 后端
- **框架**: FastAPI
- **数据库**: SQLite + SQLAlchemy
- **认证**: JWT (JSON Web Token)
- **密码加密**: bcrypt

### PC前端
- **框架**: Vue 3
- **UI组件库**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **图表**: ECharts

### 移动端
- **框架**: uni-app
- **支持平台**: H5、微信小程序、App

## 项目结构

```
websyspy2/
├── backend/                 # 后端项目
│   ├── database/           # 数据库相关
│   │   ├── models.py       # 数据模型
│   │   └── database.py     # 数据库连接
│   ├── schemas/            # Pydantic模型
│   │   └── schemas.py
│   ├── routers/            # 路由
│   │   ├── auth.py         # 认证路由
│   │   ├── students.py     # 学生管理路由
│   │   ├── payments.py     # 缴费管理路由
│   │   └── profile.py      # 个人信息路由
│   ├── utils/              # 工具函数
│   │   └── auth.py         # 认证工具
│   ├── main.py             # 主入口文件
│   ├── init_data.py        # 初始化数据脚本
│   └── requirements.txt    # 依赖包
├── frontend/               # PC前端项目
│   ├── src/
│   │   ├── views/          # 页面组件
│   │   │   ├── Login.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── Students.vue
│   │   │   ├── Payments.vue
│   │   │   ├── Profile.vue
│   │   │   └── Registration.vue
│   │   ├── layout/         # 布局组件
│   │   │   └── Layout.vue
│   │   ├── router/         # 路由配置
│   │   │   └── index.js
│   │   ├── stores/         # 状态管理
│   │   │   └── auth.js
│   │   ├── utils/          # 工具函数
│   │   │   └── api.js
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
└── mobile/                 # 移动端项目
    ├── pages/              # 页面
    │   ├── login/
    │   ├── index/
    │   ├── profile/
    │   ├── registration/
    │   ├── status/
    │   ├── education/
    │   ├── awards/
    │   └── papers/
    ├── common/             # 公共文件
    │   ├── api.js
    │   └── uni.css
    ├── App.vue
    ├── main.js
    ├── manifest.json
    └── pages.json
```

## 主要功能

### 1. 学籍管理
- 新生报到管理
- 新生数据导入与学号编排
- 学生基本信息维护
- 学籍变更申请（休学、复学、转学、退学、专业调整）
- 信息变更审核

### 2. 缴费管理
- 手动缴费记录
- 批量缴费导入（支持Excel/CSV）
- 欠费学生统计
- 缴费历史查询

### 3. 个人信息管理
- 基本信息查看与修改
- 学历信息管理
- 获奖情况记录
- 论文发表记录
- 照片上传

### 4. 学期注册
- 在线注册申请
- 注册状态查询
- 注册历史记录

### 5. 数据统计
- 学生总数统计
- 已注册/未注册统计
- 已缴费/欠费统计
- 按学院/专业分布统计
- 图表可视化展示

### 6. 权限管理
- 管理员角色：完整管理权限
- 学生角色：个人信息查看与修改

## 安装与运行

### 后端启动

1. 进入后端目录：
```bash
cd backend
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 初始化数据库（创建测试数据）：
```bash
python init_data.py
```

4. 启动后端服务：
```bash
python main.py
```
或使用 uvicorn：
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将运行在 `http://localhost:8000`

API文档地址：`http://localhost:8000/docs`

### 测试账号

- **管理员**:
  - 用户名: `admin`
  - 密码: `admin123`

- **学生**:
  - 用户名: `2024001` (张三)
  - 密码: `123456`

### PC前端启动

1. 进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动开发服务器：
```bash
npm run dev
```

前端服务将运行在 `http://localhost:3000`

### 移动端启动

1. 使用 HBuilderX 打开 `mobile` 目录
2. 选择运行到浏览器或真机运行

或使用 npm 方式（需要安装 @dcloudio/vite-plugin-uni）：
```bash
cd mobile
npm install
npm run dev:h5
```

## API 接口说明

### 认证接口
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/register` - 用户注册

### 学生管理接口
- `GET /api/students` - 获取学生列表（分页、筛选）
- `GET /api/students/{student_id}` - 获取单个学生信息
- `POST /api/students` - 新增学生
- `PUT /api/students/{student_id}` - 更新学生信息
- `DELETE /api/students/{student_id}` - 删除学生
- `GET /api/students/my/info` - 获取当前学生信息
- `GET /api/students/statistics/summary` - 获取统计数据

### 缴费管理接口
- `GET /api/payments` - 获取缴费记录
- `POST /api/payments` - 新增缴费记录
- `POST /api/payments/import` - 批量导入缴费
- `GET /api/payments/arrears` - 获取欠费学生列表

### 个人信息接口
- `GET /api/profile/education` - 获取学历信息
- `POST /api/profile/education` - 新增学历信息
- `PUT /api/profile/education/{id}` - 更新学历信息
- `DELETE /api/profile/education/{id}` - 删除学历信息
- `GET /api/profile/awards` - 获取获奖记录
- `GET /api/profile/papers` - 获取论文记录
- `POST /api/profile/photo` - 上传照片
- `POST /api/profile/info-change` - 申请信息变更
- `GET /api/profile/info-change` - 获取变更申请列表
- `PUT /api/profile/info-change/{id}/approve` - 审核变更申请

## 数据库表结构

系统包含以下核心数据表：

1. **users** - 用户表（管理员、学生）
2. **students** - 学生基本信息表
3. **enrollments** - 入学/报到记录表
4. **registrations** - 学期注册记录表
5. **student_status_changes** - 学籍变更记录表
6. **payments** - 缴费记录表
7. **education_records** - 学历信息表
8. **awards** - 获奖记录表
9. **papers** - 论文记录表
10. **info_change_requests** - 信息变更申请表

## 功能特点

1. **清晰的模块化架构**：前后端分离，各模块职责明确
2. **完整的权限控制**：基于角色的权限管理（admin/student）
3. **丰富的统计功能**：多维度数据统计与图表展示
4. **批量数据处理**：支持Excel/CSV文件批量导入
5. **响应式设计**：PC端自适应布局，移动端友好交互
6. **详细的代码注释**：核心功能均有详细注释说明
7. **预置测试数据**：方便快速上手测试功能

## 开发说明

### 后端开发规范
- 使用 Pydantic 进行数据验证
- 路由按功能模块拆分
- 数据库操作使用 SQLAlchemy ORM
- 统一的异常处理和响应格式

### 前端开发规范
- 使用 Vue 3 Composition API
- 组件化开发，复用性高
- 使用 Element Plus 统一UI风格
- 接口请求统一封装

## 许可证

MIT License
