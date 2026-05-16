# 研究生管理系统

基于 FastAPI + Vue + UniApp 的研究生学业预警管理系统，支持PC端和移动端访问。

## 项目结构

```
websyspy8/
├── backend/              # 后端服务 (Python + FastAPI + SQLite)
│   ├── app/
│   │   ├── routers/     # API路由
│   │   ├── models.py    # 数据模型
│   │   ├── schemas.py   # Pydantic模型
│   │   ├── auth.py      # 认证模块
│   │   ├── database.py  # 数据库配置
│   │   └── main.py      # 应用入口
│   ├── requirements.txt # Python依赖
│   └── init_data.py     # 初始化数据脚本
├── frontend/             # PC端前端 (Vue 3 + Element Plus)
│   ├── src/
│   │   ├── views/       # 页面组件
│   │   ├── router/      # 路由配置
│   │   ├── stores/      # 状态管理
│   │   └── utils/       # 工具函数
│   └── package.json     # Node依赖
└── mobile/               # 移动端 (UniApp + Vue 3)
    ├── pages/           # 页面组件
    ├── manifest.json    # 应用配置
    └── pages.json       # 路由配置
```

## 功能模块

### 1. 用户认证
- 管理员登录
- 学生登录
- JWT令牌认证

### 2. 学生管理
- 学生信息CRUD
- 批量导入导出
- 院系/专业/年级筛选

### 3. 学业预警
- 预警事项设置
- 预警内容配置
- 预警记录管理
- 触发预警发送
- 学生查看预警

### 4. 进度管理
- 进度流程配置
- 学生进度查询
- 进度状态更新

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 启动后端

**方式一：使用批处理脚本（推荐）**
```bash
# Windows
双击 start_backend.bat
```

**方式二：手动启动**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python init_data.py    # 初始化数据库和测试数据
uvicorn app.main:app --reload
```

后端服务将在 http://localhost:8000 启动
API文档：http://localhost:8000/docs

### 启动PC前端

**方式一：使用批处理脚本（推荐）**
```bash
# Windows
双击 start_frontend.bat
```

**方式二：手动启动**
```bash
cd frontend
npm install
npm run dev
```

前端服务将在 http://localhost:3000 启动

### 启动移动端
移动端使用HBuilderX打开`mobile`目录，运行到浏览器或模拟器。

## 默认账号

| 角色   | 用户名   | 密码         |
|--------|----------|--------------|
| 管理员 | admin    | admin123     |
| 学生   | student1 | student123   |
| 学生   | student2 | student123   |

## 技术栈

### 后端
- **FastAPI**: 现代、高性能的Python Web框架
- **SQLAlchemy**: ORM数据库工具
- **SQLite**: 轻量级关系型数据库
- **Pydantic**: 数据验证
- **python-jose**: JWT令牌处理
- **passlib**: 密码哈希

### PC前端
- **Vue 3**: 渐进式JavaScript框架
- **Vite**: 下一代前端构建工具
- **Vue Router**: 官方路由管理器
- **Pinia**: 状态管理库
- **Element Plus**: Vue 3组件库
- **Axios**: HTTP客户端
- **ECharts**: 数据可视化图表库

### 移动端
- **UniApp**: 跨平台应用开发框架
- **Vue 3**: 核心框架
- **Flex布局**: 响应式布局

## API端点

### 认证相关
- `POST /auth/login` - 用户登录
- `GET /auth/users/me` - 获取当前用户信息

### 学生管理
- `GET /students` - 获取学生列表
- `POST /students` - 创建学生
- `PUT /students/{id}` - 更新学生
- `DELETE /students/{id}` - 删除学生

### 预警管理
- `GET /warning/items` - 获取预警事项列表
- `POST /warning/items` - 创建预警事项
- `PUT /warning/items/{id}` - 更新预警事项
- `DELETE /warning/items/{id}` - 删除预警事项
- `POST /warning/trigger/{id}` - 触发预警
- `GET /warning/records` - 获取预警记录
- `PUT /warning/records/{id}/read` - 标记已读

### 进度管理
- `GET /progress/processes` - 获取进度流程
- `POST /progress/processes` - 创建进度流程
- `GET /progress/student` - 获取学生进度

## 开发说明

### 后端开发
- 所有API接口都在 `backend/app/routers/` 目录下
- 数据模型在 `backend/app/models.py`
- 数据验证Schema在 `backend/app/schemas.py`

### 前端开发
- 页面组件在 `frontend/src/views/` 目录
- 路由配置在 `frontend/src/router/index.js`
- 状态管理在 `frontend/src/stores/`
- API请求工具在 `frontend/src/utils/request.js`

## 注意事项

1. 首次启动需要运行 `init_data.py` 初始化数据库和测试数据
2. 后端默认端口8000，前端默认端口3000
3. 移动端需要配置正确的API地址
4. 生产环境请修改JWT密钥和数据库配置

## 许可证

MIT License
