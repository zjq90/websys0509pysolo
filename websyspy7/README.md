# 研究生管理系统

基于 Python + FastAPI + SQLite + Vue + UniApp 的研究生管理系统，支持 PC 端和移动端。

## ✨ 已修复问题

1. ✅ **前端启动命令** - 添加了 `npm run dev` 命令
2. ✅ **后端数据库初始化** - 修复了表创建顺序问题
3. ✅ **UniApp 项目配置** - 补充了完整的项目文件
4. ✅ **启动脚本优化** - 增加错误处理和环境检查

## 技术栈

### 后端
- **Python 3.8+** - 编程语言
- **FastAPI** - Web 框架
- **SQLite** - 数据库
- **SQLAlchemy** - ORM 框架
- **Pydantic** - 数据验证
- **JWT** - 身份认证

### 前端 (PC)
- **Vue 3** - 前端框架
- **Vite** - 构建工具
- **Element Plus** - UI 组件库
- **ECharts** - 图表库
- **Axios** - HTTP 客户端

### 移动端 (UniApp)
- **UniApp** - 跨平台框架（支持 H5、小程序、App）

## 功能特性

### 1. 学科管理
- 学术学科、专业学位、重点学科信息管理
- 学科增删改查操作
- 学科类型、级别、所属学院管理
- 支持搜索和分类筛选

### 2. 数据采集分析
- 招生数据统计分析（年度招生趋势）
- 学籍数据统计（按学科、年级、状态分布）
- 学位数据统计
- 毕业数据统计
- 可视化图表展示（折线图、饼图、柱状图、漏斗图）

### 3. 学位论文评审管理
- 论文信息管理（题目、摘要、关键词、提交日期）
- 在线评审功能（打分、评审意见）
- 评审状态跟踪
- 管理端汇总查看评审结果

### 4. 用户角色
- **管理员**：拥有所有管理权限
- **学生**：查看个人信息、论文、数据统计

## 项目结构

```
websyspy7/
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── routers/        # API 路由模块
│   │   │   ├── users.py           # 用户管理
│   │   │   ├── disciplines.py     # 学科管理
│   │   │   ├── students.py        # 学生管理
│   │   │   ├── theses.py          # 论文管理
│   │   │   └── statistics.py      # 数据统计
│   │   ├── __init__.py
│   │   ├── main.py          # 应用入口
│   │   ├── database.py      # 数据库配置
│   │   ├── models.py        # 数据模型
│   │   ├── schemas.py       # Pydantic 模式
│   │   └── auth.py          # 认证工具
│   ├── init_data.py         # 测试数据初始化
│   ├── requirements.txt     # 依赖列表
│   └── graduate_management.db  # SQLite 数据库（运行后生成）
├── frontend/                # PC 前端项目
│   ├── src/
│   │   ├── views/           # 页面组件
│   │   │   ├── Login.vue          # 登录页
│   │   │   ├── Layout.vue         # 布局页
│   │   │   ├── Dashboard.vue      # 仪表盘
│   │   │   ├── Disciplines.vue    # 学科管理
│   │   │   ├── Students.vue       # 学生管理
│   │   │   ├── Theses.vue         # 论文管理
│   │   │   ├── ThesesReview.vue   # 论文评审
│   │   │   ├── Statistics.vue     # 数据统计
│   │   │   └── Profile.vue        # 个人中心
│   │   ├── router/         # 路由配置
│   │   ├── api/            # API 接口
│   │   ├── main.js         # 入口文件
│   │   ├── App.vue         # 根组件
│   │   └── style.css       # 样式文件
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
├── mobile/                  # 移动端项目 (UniApp)
│   ├── pages/              # 页面目录
│   ├── App.vue             # 应用入口
│   ├── main.js             # 主入口
│   ├── manifest.json       # 应用配置
│   ├── pages.json          # 页面路由
│   └── README.md           # 移动端文档
├── start.bat                # Windows 一键启动脚本
└── README.md
```

## 🚀 快速启动 (Windows)

### 环境要求
- Python 3.8+
- Node.js 16+ (前端需要)

### 一键启动

```bash
# 双击运行或在项目根目录执行
start.bat
```

启动脚本会自动：
1. ✅ 检查 Python 和 Node.js 环境
2. ✅ 创建 Python 虚拟环境并安装依赖
3. ✅ 初始化数据库和测试数据
4. ✅ 启动后端服务
5. ✅ 安装前端依赖并启动前端服务

## 🔧 手动启动步骤

### 后端启动

```bash
cd backend

# 创建虚拟环境（仅首次）
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate.bat

# 安装依赖（仅首次或依赖更新）
pip install -r requirements.txt

# 初始化测试数据（仅首次或需要重置数据时）
python init_data.py

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- **后端服务地址**: http://localhost:8000
- **API 文档地址**: http://localhost:8000/docs

### PC 前端启动

```bash
cd frontend

# 安装依赖（仅首次或依赖更新）
npm install

# 启动开发服务
npm run dev
# 或 npm run serve
```

- **前端服务地址**: http://localhost:3000

### 移动端 (UniApp) 启动

详见 [mobile/README.md](mobile/README.md)

**推荐方式**：使用 HBuilderX 导入 `mobile` 文件夹运行

## 🔐 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 学生 | student1 | student123 |
| 学生 | student2 | student123 |
| 学生 | student3 | student123 |
| 学生 | student4 | student123 |
| 学生 | student5 | student123 |

## 📡 API 接口说明

### 用户认证
- `POST /api/login` - 用户登录
- `GET /api/users/me` - 获取当前用户信息

### 学科管理
- `GET /api/disciplines` - 获取学科列表（支持查询参数）
- `GET /api/disciplines/{id}` - 获取学科详情
- `POST /api/disciplines` - 创建学科（管理员权限）
- `PUT /api/disciplines/{id}` - 更新学科（管理员权限）
- `DELETE /api/disciplines/{id}` - 删除学科（管理员权限）

### 学生管理
- `GET /api/students` - 获取学生列表
- `POST /api/students` - 创建学生
- `PUT /api/students/{id}` - 更新学生
- `DELETE /api/students/{id}` - 删除学生

### 论文管理
- `GET /api/theses` - 获取论文列表
- `GET /api/theses/{id}` - 获取论文详情
- `POST /api/theses` - 创建论文
- `PUT /api/theses/{id}` - 更新论文
- `GET /api/theses/{id}/reviews` - 获取论文评审
- `PUT /api/theses/reviews/{id}` - 提交评审意见

### 数据统计
- `GET /api/statistics` - 获取概览统计
- `GET /api/statistics/students` - 获取学生统计
- `GET /api/statistics/enrollments` - 获取招生统计

## 📊 数据库表

| 表名 | 说明 |
|------|------|
| users | 用户账号表 |
| students | 学生信息表 |
| admins | 管理员信息表 |
| disciplines | 学科表 |
| theses | 学位论文表 |
| thesis_reviews | 论文评审记录表 |
| enrollments | 招生数据表 |
| graduations | 毕业数据表 |

## 💡 开发说明

1. 后端支持自动生成 OpenAPI 文档
2. 代码模块化结构清晰，各功能独立封装
3. 数据库模型与 Pydantic 模式分离管理
4. 全局 CORS 配置支持跨域请求
5. JWT 令牌认证机制保证接口安全
6. 基于角色的权限控制管理

## 🌐 浏览器支持

- ✅ Chrome (推荐)
- ✅ Firefox
- ✅ Edge
- ✅ Safari

## ❓ 常见问题

### Q: 运行 init_data.py 时出现数据库错误？
A: 这通常是因为数据库文件已存在且表结构有变化。可以删除 `backend/graduate_management.db` 文件后重新运行。

### Q: npm run dev 提示找不到命令？
A: 确保在 frontend 目录下执行，并且已经运行 `npm install` 安装依赖。

### Q: UniApp 项目在 HBuilderX 中报错？
A: 确保导入的是 `mobile` 文件夹，检查 HBuilderX 是否安装了必要的插件。

## 📝 许可证

MIT License

---

**如有问题，请查看各子目录的 README 文档！**
