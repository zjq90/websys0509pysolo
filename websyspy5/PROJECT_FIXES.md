
# 研究生学位管理系统 - 问题修复总结

## 已修复的问题

### 1. 后端相对导入错误
**问题**: `ImportError: attempted relative import beyond top-level package`

**原因**: 后端代码中使用了相对导入（`from ..database...`），但直接运行脚本时使用绝对导入。

**修复文件**:
- `backend/main.py` - 去掉相对导入前缀
- `backend/core/security.py` - 去掉相对导入前缀  
- `backend/api/auth.py` - 去掉相对导入前缀
- `backend/api/students.py` - 去掉相对导入前缀
- `backend/api/theses.py` - 去掉相对导入前缀
- `backend/api/degree.py` - 去掉相对导入前缀
- `backend/api/achievements.py` - 去掉相对导入前缀
- `backend/api/colleges.py` - 去掉相对导入前缀

**修复内容**: 将所有 `from ..module` 改为 `from module`

### 2. init_data.py 数据库表不存在
**问题**: `sqlite3.OperationalError: no such table: users`

**原因**: 初始化数据前没有创建数据库表。

**修复文件**: `backend/init_data.py`

**修复内容**: 在函数开始处添加 `Base.metadata.create_all(bind=engine)` 先创建所有表

### 3. 前端 App.vue 空行问题
**问题**: ESLint Parsing error

**修复文件**: `frontend/src/App.vue`

**修复内容**: 移除文件开头的空行

### 4. 移动端目录结构问题
**问题**: UniApp 需要 src 目录结构

**修复内容**: 
- 将所有 pages/, components/, stores/, utils/, styles/, App.vue, main.js, pages.json, manifest.json, uni.scss 移动到 src/ 目录下

## 项目结构

```
websyspy5/
├── backend/                          # FastAPI 后端
│   ├── api/                         # API 路由
│   │   ├── auth.py
│   │   ├── students.py
│   │   ├── theses.py
│   │   ├── degree.py
│   │   ├── achievements.py
│   │   └── colleges.py
│   ├── core/security.py             # 认证安全
│   ├── database/                    # 数据库
│   │   ├── models.py
│   │   └── session.py
│   ├── schemas/schemas.py           # Pydantic 模型
│   ├── init_data.py                 # 测试数据初始化
│   ├── main.py                      # 应用入口
│   └── requirements.txt
├── frontend/                         # Vue 前端
│   └── src/
│       ├── App.vue
│       └── ...
└── mobile/                           # UniApp 移动端
    ├── src/
    │   ├── pages/                    # 页面
    │   │   ├── login/
    │   │   ├── index/
    │   │   ├── thesis/
    │   │   ├── plagiarism/
    │   │   ├── achievements/
    │   │   ├── degree/
    │   │   ├── profile/
    │   │   └── admin/
    │   ├── components/               # 通用组件
    │   ├── stores/                   # Pinia 状态管理
    │   ├── utils/                    # 工具函数
    │   ├── styles/                   # 样式
    │   ├── App.vue
    │   ├── main.js
    │   ├── pages.json
    │   ├── manifest.json
    │   └── uni.scss
    ├── index.html
    ├── vite.config.js
    └── package.json
```

## 运行说明

### 后端 (FastAPI)

**1. 进入后端目录**
```bash
cd backend
```

**2. 安装依赖**
```bash
pip install fastapi uvicorn sqlalchemy python-jose[cryptography] passlib python-multipart
```

**3. 初始化测试数据**
```bash
py init_data.py
```

**4. 启动服务**
```bash
py -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**5. 访问API文档**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 前端 (Vue)

**1. 进入前端目录**
```bash
cd frontend
```

**2. 安装依赖**
```bash
npm install
```

**3. 启动开发服务**
```bash
npm run serve
```

**4. 访问前端**
- http://localhost:3000

### 移动端 (UniApp)

**支持平台**: H5、微信小程序、App

**1. 进入移动端目录**
```bash
cd mobile
```

**2. 安装依赖**
```bash
npm install
```

**3. H5 开发模式**
```bash
npm run dev:h5
```

**4. 微信小程序开发模式**
```bash
npm run dev:mp-weixin
```

**5. 生产构建**
```bash
# H5
npm run build:h5

# 微信小程序
npm run build:mp-weixin

# App (需要 HBuilderX)
npm run build:app
```

## 测试账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 系统管理员 | admin | admin123 |
| 学院管理员 | college_admin | admin123 |
| 学生 | zhangsan | 123456 |
| 学生 | lisi | 123456 |
| 学生 | wangwu | 123456 |
| 学生 | zhaoliu | 123456 |
| 学生 | sunqi | 123456 |

## 功能模块

### 学生端
1. 论文管理 - 提交、查看、修改论文
2. 查重管理 - 提交查重、查看结果
3. 科研成果 - 上传成果、查看审核状态
4. 学位申请 - 提交申请、查看审核进度
5. 个人中心 - 个人信息、统计

### 管理端
1. 学生管理 - 学生信息CRUD
2. 论文审核 - 学院/学校两级审核
3. 学位审核 - 自动+人工审核
4. 学院专业管理 - 配置学院和专业
5. 证书管理 - 生成和打印学位证书

### API 端点
- `POST /api/auth/login` - 登录
- `POST /api/auth/register` - 注册
- `GET /api/auth/me` - 获取当前用户
- `GET /api/students` - 获取学生列表
- `POST /api/students` - 创建学生
- `GET /api/theses` - 获取论文列表
- `POST /api/theses` - 提交论文
- `POST /api/theses/{id}/college-review` - 学院审核
- `POST /api/theses/{id}/university-review` - 学校审核
- `GET /api/degree/applications` - 学位申请列表
- `POST /api/degree/applications` - 提交学位申请
- `GET /api/achievements` - 科研成果列表
- `POST /api/achievements` - 提交科研成果
- `GET /api/colleges` - 学院列表
- `POST /api/colleges` - 创建学院

## 技术栈

### 后端
- FastAPI - Web框架
- SQLAlchemy - ORM
- SQLite - 数据库
- Python-JOSE - JWT认证
- Passlib - 密码哈希

### 前端
- Vue 3 - 前端框架
- Vuex - 状态管理
- Vue Router - 路由
- Element Plus - UI组件库
- Axios - HTTP客户端

### 移动端
- UniApp - 跨端框架
- Vue 3 - 前端框架
- Pinia - 状态管理
- Vite - 构建工具

## 常见问题

### 后端无法启动
- 检查端口8000是否被占用
- 确保Python 3.8+已安装
- 确保所有依赖已安装

### 数据库错误
- 删除 `graduate_management.db` 文件重新初始化
- 运行 `python init_data.py` 重新创建数据库

### 前端API请求失败
- 确保后端服务已启动
- 检查浏览器控制台的CORS错误

### 移动端运行问题
- H5: 确保Vite配置正确
- 微信小程序: 需要在微信开发者工具中导入 `dist/dev/mp-weixin`
- App: 需要使用HBuilderX进行云打包或本地打包
