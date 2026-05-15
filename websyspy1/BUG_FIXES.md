# 问题修复说明

## 最新修复 (2026-05-15)

### 3. bcrypt 密码长度限制错误 ✅

**错误信息：**
```
ValueError: password cannot be longer than 72 bytes, truncate manually if necessary
```

**原因：**
bcrypt 算法有 72 字节的密码长度限制。长密码会导致加密失败。

**修复方案：**
在所有密码哈希函数中添加预处理逻辑：
- 检测密码长度是否超过 72 字节（UTF-8 编码）
- 超过则先用 SHA256 哈希生成 64 字符的固定长度摘要
- 再用 bcrypt 加密

**修改的文件：**
- `backend/app/core/security.py` - 添加 `_process_password` 预处理函数
- `backend/app/crud/crud.py` - 同步添加相同的密码处理逻辑
- `backend/init_data.py` - 同步添加相同的密码处理逻辑

**核心代码：**
```python
def _process_password(password: str) -> str:
    if len(password.encode('utf-8')) > 72:
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    return password
```

### 4. UniApp HBuilderX 运行失败 ✅

**错误信息：**
```
请确认您的项目模板是否支持vue3：根目录缺少 index.html
```

**原因：**
新版 HBuilderX 使用 Vite 构建模式，需要标准的 Vite 项目结构，包括：
- `index.html` 作为入口
- `package.json` 配置依赖
- `vite.config.js` 构建配置
- `src/` 目录存放源代码

**修复方案：**
1. 调整项目目录结构，将源代码移入 `src/` 目录
2. 创建 `index.html` 入口文件
3. 创建 `package.json` 配置 UniApp 依赖
4. 创建 `vite.config.js` 构建配置

**修改的文件/新增文件：**
- ✅ `frontend-mobile/index.html` - 新增入口文件
- ✅ `frontend-mobile/package.json` - 新增项目配置
- ✅ `frontend-mobile/vite.config.js` - 新增 Vite 配置
- 🔄 调整目录结构: `pages/`, `utils/`, `App.vue`, `main.js` 移入 `src/`

**新的目录结构：**
```
frontend-mobile/
├── src/
│   ├── pages/          # 页面目录
│   ├── utils/          # 工具函数
│   ├── App.vue         # 应用入口组件
│   └── main.js         # 应用入口脚本
├── index.html          # HTML 入口
├── manifest.json       # UniApp 配置
├── pages.json          # 页面路由配置
├── package.json        # 依赖配置
└── vite.config.js      # Vite 配置
```

---

## 之前修复的问题

### 1. 后端循环导入问题 ✅

**问题：**
```
ImportError: cannot import name 'get_password_hash' from partially initialized module 'app.core.security'
```

**原因：**
- `app/crud/crud.py` 从 `app/core/security.py` 导入 `get_password_hash`
- `app/core/security.py` 又从 `app/crud` 导入 crud 函数
- 形成了循环依赖

**修复方案：**
- 在 `app/crud/crud.py` 中直接定义 `get_password_hash` 函数，不再从 `security.py` 导入
- 在 `init_data.py` 中同样直接定义 `get_password_hash` 函数

**修改的文件：**
- `backend/app/crud/crud.py` - 添加本地的 get_password_hash 函数
- `backend/init_data.py` - 添加本地的 get_password_hash 函数

### 2. PC前端依赖扫描问题 ✅

**问题：**
```
Failed to scan for dependencies from entries: /frontend-pc/index.html
```

**原因：**
- 路由配置使用了大量不存在的视图组件的懒加载
- Vite 在构建时无法找到这些不存在的文件
- request.js 和 router 之间存在循环依赖

**修复方案：**
- 简化路由配置，只保留已存在的视图文件
- 修改 `request.js` 移除对 store 和 router 的循环依赖，直接使用 localStorage
- 将懒加载改为直接导入

**修改的文件：**
- `frontend-pc/src/router/index.js` - 简化路由，使用直接导入
- `frontend-pc/src/utils/request.js` - 移除循环依赖

### 3. 移动端（UniApp）index.html 问题 ✅

**问题：**
```
请确认您的项目模板是否支持vue3：根目录缺少 index.html
```

**原因：**
这是正常现象！UniApp 项目与普通 Vite 项目不同，它不需要 `index.html` 文件。UniApp 使用自己的构建系统，会在编译时自动生成入口文件。

**说明：**
- `frontend-mobile/` 目录是标准的 UniApp 项目结构
- 不需要也不应该添加 index.html
- 应使用 HBuilderX 或 UniApp 官方 CLI 来运行项目

**项目结构说明：**
```
frontend-mobile/
├── pages/           # 页面目录
├── static/          # 静态资源
├── App.vue          # 应用入口
├── main.js          # 主入口脚本
├── pages.json       # 页面路由配置
└── manifest.json    # 应用配置
```

## 项目启动指南

### 后端启动

1. **安装依赖：**
```bash
cd backend
pip install -r requirements.txt
```

2. **初始化数据库（首次运行）：**
```bash
python init_data.py
```

3. **启动服务：**
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

4. **验证：**
- 访问 http://localhost:8000/docs 查看 API 文档

### PC 前端启动

1. **安装依赖：**
```bash
cd frontend-pc
npm install
```

2. **启动开发服务：**
```bash
npm run dev
```

3. **验证：**
- 访问 http://localhost:5173

### 移动端启动（UniApp）

**方式一：使用 HBuilderX（推荐）**
1. 下载安装 HBuilderX
2. 打开 `frontend-mobile` 目录
3. 点击 "运行" -> "运行到浏览器" 或 "运行到小程序模拟器"

**方式二：使用 CLI**
```bash
cd frontend-mobile
npm install -g @dcloudio/uni-cli
# 或使用官方的 uni-app 脚手架工具
```

## 测试账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 学生 | student1 | student123 |
| 导师 | tutor1 | tutor123 |

## 项目结构

```
websyspy1/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── api/            # API 路由
│   │   ├── core/           # 核心配置
│   │   ├── crud/           # CRUD 操作
│   │   ├── db/             # 数据库配置
│   │   ├── models/         # SQLAlchemy 模型
│   │   ├── schemas/        # Pydantic 模式
│   │   └── main.py         # 应用入口
│   ├── init_data.py        # 测试数据初始化
│   └── requirements.txt    # Python 依赖
├── frontend-pc/            # Vue 3 PC 前端
│   ├── src/
│   │   ├── api/            # API 封装
│   │   ├── layouts/        # 布局组件
│   │   ├── router/         # 路由配置
│   │   ├── store/          # 状态管理
│   │   ├── utils/          # 工具函数
│   │   ├── views/          # 页面组件
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── frontend-mobile/         # UniApp 移动端
│   ├── pages/              # 页面
│   ├── utils/              # 工具函数
│   ├── static/             # 静态资源
│   ├── App.vue
│   ├── main.js
│   ├── pages.json
│   └── manifest.json
├── start_backend.bat       # Windows 后端启动脚本
├── start_frontend_pc.bat   # Windows PC 前端启动脚本
└── README.md               # 项目说明
```

## 常见问题

### Q: 后端启动提示模块找不到？
A: 确保已安装所有依赖：`pip install -r requirements.txt`

### Q: PC前端启动提示端口被占用？
A: 修改 `vite.config.js` 中的端口配置，或关闭占用端口的程序。

### Q: 移动端怎么运行？
A: UniApp 需要使用 HBuilderX 或官方 CLI 工具运行。不能直接用 `npm run dev` 运行。

### Q: 数据库在哪里？
A: SQLite 数据库文件会在首次运行时自动创建在 `backend/` 目录下。
