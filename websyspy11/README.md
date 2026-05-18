# 研究生考勤管理系统

基于 FastAPI + SQLite + Vue3 + UniApp 的研究生考勤管理系统，支持会议管理、考勤打卡、请假审批等功能。

## 功能特性

### 后端 (FastAPI)
- ✅ 用户认证与授权 (JWT)
- ✅ 会议管理（创建、查询、详情）
- ✅ 考勤打卡（定位验证、手动打卡）
- ✅ 请假管理（申请、审批、查询）
- ✅ 统计报表与数据导出 (Excel/CSV)
- ✅ 二维码生成
- ✅ RESTful API 接口

### 前端 (Vue3 + Element Plus)
- ✅ 用户登录/登出
- ✅ 仪表盘统计
- ✅ 会议列表与详情
- ✅ 考勤记录查询
- ✅ 请假申请与审批
- ✅ 用户管理（管理员）
- ✅ 统计报表（ECharts可视化）
- ✅ 个人中心

### 移动端 (UniApp)
- ✅ 多端支持（H5、微信小程序、App）
- ✅ 首页概览
- ✅ 考勤打卡
- ✅ 请假申请
- ✅ 个人中心

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn
- HBuilderX（移动端开发，可选）

### 一、启动后端服务

#### 方式1：使用启动脚本（Windows推荐）
```bash
# 1. 双击运行 start.bat，选择选项1启动后端
# 或直接运行
start.bat
```

#### 方式2：手动启动
```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 初始化数据库（创建表和测试数据）
python database/init_db.py

# 启动服务
python main.py
```

后端服务启动后访问：
- API 地址：http://localhost:8000
- API 文档：http://localhost:8000/docs
- ReDoc 文档：http://localhost:8000/redoc

### 二、启动前端服务

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务
npm run serve
```

前端访问地址：http://localhost:3000

### 三、移动端运行

#### 方式1：HBuilderX 运行（推荐）
1. 下载安装 HBuilderX：https://www.dcloud.io/hbuilderx.html
2. 打开 HBuilderX，选择 `文件` -> `打开目录`，选择 `mobile` 文件夹
3. 点击 `运行` -> `运行到浏览器` -> `Chrome`（H5开发）
4. 或点击 `运行` -> `运行到小程序模拟器` -> `微信开发者工具`

#### 方式2：命令行运行
```bash
cd mobile

# 安装依赖
npm install

# H5 开发
npm run dev:h5

# 微信小程序开发
npm run dev:mp-weixin
```

## 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 学生 | student001 - student010 | 123456 |

## 项目结构

```
websyspy11/
├── backend/                 # 后端项目
│   ├── database/           # 数据库目录
│   │   ├── init_db.py     # 数据库初始化脚本
│   │   └── attendance.db  # SQLite数据库（运行后生成）
│   ├── routers/            # API路由
│   │   ├── auth.py        # 认证API
│   │   ├── users.py       # 用户API
│   │   ├── meetings.py    # 会议API
│   │   ├── attendance.py  # 考勤API
│   │   ├── leave.py       # 请假API
│   │   └── statistics.py  # 统计API
│   ├── config.py           # 配置文件
│   ├── database.py         # 数据库工具
│   ├── auth.py            # JWT工具
│   ├── main.py            # 主入口
│   └── requirements.txt   # Python依赖
│
├── frontend/               # PC前端项目
│   ├── public/
│   ├── src/
│   │   ├── views/         # 页面组件
│   │   │   ├── Login.vue
│   │   │   ├── Layout.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── meetings/
│   │   │   ├── attendance/
│   │   │   ├── leave/
│   │   │   ├── admin/
│   │   │   └── statistics/
│   │   ├── router/
│   │   ├── stores/
│   │   ├── utils/
│   │   └── styles/
│   ├── package.json
│   └── vue.config.js
│
├── mobile/                 # 移动端项目
│   ├── pages/             # 页面文件
│   ├── static/            # 静态资源
│   ├── App.vue
│   ├── main.js
│   ├── pages.json
│   ├── manifest.json
│   ├── package.json
│   └── vite.config.js
│
├── start.bat              # Windows启动脚本
└── README.md              # 项目说明
```

## API 接口说明

### 认证接口
- `POST /auth/login` - 用户登录
- `GET /auth/me` - 获取当前用户信息

### 会议接口
- `GET /meetings/` - 获取会议列表
- `POST /meetings/` - 创建会议
- `GET /meetings/{id}` - 获取会议详情
- `GET /meetings/{id}/qrcode` - 获取会议二维码

### 考勤接口
- `POST /attendance/checkin` - 打卡
- `GET /attendance/records` - 获取打卡记录
- `GET /attendance/my` - 获取我的打卡记录

### 请假接口
- `GET /leave/types` - 获取请假类型
- `POST /leave/` - 提交请假申请
- `GET /leave/` - 获取请假列表
- `POST /leave/{id}/approve` - 审批请假

### 统计接口
- `GET /statistics/summary` - 统计概览
- `GET /statistics/my` - 我的统计
- `GET /statistics/export` - 导出考勤数据
- `GET /statistics/export-leave` - 导出请假数据

## 开发说明

### 数据库重置
如需重置数据库，删除 `backend/database/attendance.db` 文件，然后重新运行初始化脚本：
```bash
cd backend
python database/init_db.py
```

### 接口调试
访问 http://localhost:8000/docs，使用 Swagger UI 进行接口调试。

### 前端代理配置
前端开发服务器已配置代理，所有 `/api` 请求会自动转发到后端 `http://localhost:8000`。

## 技术栈

| 模块 | 技术栈 |
|------|--------|
| 后端 | FastAPI, SQLite, Pydantic, JWT, Geopy, Pandas, Qrcode |
| 前端 | Vue3, Vue Router, Pinia, Element Plus, Axios, ECharts |
| 移动端 | UniApp, Vue3, Vite |

## 注意事项

1. 启动前请确保后端服务已启动，前端才能正常调用API
2. 首次运行请先初始化数据库
3. 定位打卡功能需要HTTPS环境或localhost
4. 微信小程序需要配置合法域名和定位权限

## License

MIT
