
# 研究生学位管理系统

一个功能完善的研究生学位管理系统，包含后端API、前端Web管理界面和移动端应用。

## 技术栈

### 后端
- **FastAPI** - 现代化的Python Web框架
- **SQLAlchemy** - ORM数据库工具
- **SQLite** - 轻量级数据库
- **Pydantic** - 数据验证
- **Python-JOSE** - JWT认证
- **Passlib** - 密码加密

### 前端
- **Vue 3** - 渐进式JavaScript框架
- **Vuex** - 状态管理
- **Vue Router** - 路由管理
- **Element Plus** - UI组件库
- **Axios** - HTTP客户端

### 移动端
- **uni-app** - 跨平台应用开发框架

## 项目结构

```
websyspy5/
├── backend/                 # 后端项目
│   ├── api/                # API路由
│   │   ├── auth.py        # 认证接口
│   │   ├── students.py    # 学生管理
│   │   ├── theses.py      # 论文管理
│   │   ├── degree.py      # 学位管理
│   │   ├── achievements.py # 科研成果
│   │   └── colleges.py    # 学院专业管理
│   ├── core/               # 核心功能
│   │   └── security.py    # 安全认证
│   ├── database/           # 数据库
│   │   ├── models.py      # 数据模型
│   │   └── session.py     # 数据库会话
│   ├── schemas/            # Pydantic模式
│   │   └── schemas.py     # 请求响应模式
│   ├── init_data.py       # 初始化测试数据
│   ├── main.py            # 主应用入口
│   └── requirements.txt   # Python依赖
├── frontend/               # 前端Web项目
│   ├── public/            # 静态资源
│   ├── src/
│   │   ├── layouts/       # 布局组件
│   │   ├── views/         # 页面组件
│   │   │   ├── student/  # 学生端页面
│   │   │   └── admin/    # 管理端页面
│   │   ├── router/        # 路由
│   │   ├── store/         # 状态管理
│   │   ├── utils/         # 工具函数
│   │   ├── App.vue        # 根组件
│   │   └── main.js        # 入口文件
│   ├── package.json       # Node.js依赖
│   └── vue.config.js      # Vue配置
└── mobile/                 # uni-app移动端项目 (待完善)
```

## 功能模块

### 1. 论文查重管理
- 支持论文查重申请
- 与知网对接集成
- 一键导出学生论文上传知网
- 查询结果导出功能
- 查重结果导入系统
- 批量检测、批量导入
- 学院及学校审核

### 2. 论文评审（盲审）
- 论文评审流程管理
- 评审专家库管理
- 评审单位库管理
- 与学教中心评审对接
- 与知网查重信息对接

### 3. 毕业信息管理
- 批量设定学生毕业信息
- 毕业证书打印
- 毕业数据上报
- 导出DBF符合上报标准

### 4. 科研成果管理
- 学生论文发表记录
- 著作信息维护
- 专利信息维护
- 获奖成果记录
- 学术会议参与记录
- 核心期刊信息维护
- 在线录入与审核

### 5. 学位申请管理
- 学生在线学位申请
- 系统自动审核判断
- 学位证书号自定义编排
- 学位时限及条件控制
- 历年授予学位信息查询
- 学科综合成绩信息
- 学位外语成绩信息
- 学位审核条件维护
- 按学生类别导出国家上报DBF
- 批量导出学位授予信息表
- 批量下载学生信息
- 批量导出学位授予信息

### 6. 时间限制管理
- 管理端约束学位授予填写时限
- 控制各环节提交时间

### 7. 学位信息上报
- 按照国家上报数据要求
- 系统自动采集上报信息
- 学生信息维护
- 学院确认审核
- 学位办导出数据

### 8. 存档论文管理
- 管理端编辑存档论文要求
- 管理端在线查看、审核、下载
- 学生在规定时间内上传存档论文
- 支持PDF及Word格式

### 9. 证书打印管理
- 学位证和毕业证打印
- 根据花纹模板进行设定
- 自动生成电子版证书
- 支持批量打印

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 后端启动

1. 进入后端目录
```bash
cd backend
```

2. 创建虚拟环境（推荐）
```bash
python -m venv venv
```

3. 激活虚拟环境
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. 安装依赖
```bash
pip install -r requirements.txt
```

5. 初始化测试数据
```bash
python init_data.py
```

6. 启动后端服务
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

API文档地址：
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

前端服务将在 http://localhost:3000 启动

### 默认测试账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 学院管理员 | college_admin | admin123 |
| 学生 | zhangsan | 123456 |
| 学生 | lisi | 123456 |
| 学生 | wangwu | 123456 |

## 数据库设计

### 主要数据表
1. **users** - 用户表（管理员、学生、专家）
2. **colleges** - 学院表
3. **majors** - 专业表
4. **students** - 学生信息表
5. **theses** - 论文表
6. **plagiarism_checks** - 查重记录表
7. **experts** - 专家表
8. **review_units** - 评审单位表
9. **blind_reviews** - 盲审记录表
10. **degree_applications** - 学位申请表
11. **research_achievements** - 科研成果表
12. **academic_scores** - 学业成绩表
13. **degree_settings** - 系统设置表
14. **archive_requirements** - 存档要求表
15. **certificate_templates** - 证书模板表

## API接口说明

### 认证接口
- `POST /api/auth/login` - 用户登录
- `POST /api/auth/register` - 用户注册
- `GET /api/auth/me` - 获取当前用户信息

### 学生管理
- `GET /api/students` - 获取学生列表
- `POST /api/students` - 创建学生
- `GET /api/students/{id}` - 获取学生详情
- `PUT /api/students/{id}` - 更新学生信息
- `DELETE /api/students/{id}` - 删除学生

### 论文管理
- `GET /api/theses` - 获取论文列表
- `POST /api/theses` - 创建论文
- `POST /api/theses/{id}/submit` - 提交论文
- `POST /api/theses/{id}/college-review` - 学院审核
- `POST /api/theses/{id}/university-review` - 学校审核

### 查重管理
- `POST /api/theses/{id}/plagiarism-check` - 申请查重
- `GET /api/theses/{id}/plagiarism-check` - 获取查重记录
- `POST /api/plagiarism-check/batch-export` - 批量导出查重结果

### 学位管理
- `GET /api/degree/applications` - 获取学位申请列表
- `POST /api/degree/applications` - 创建学位申请
- `POST /api/degree/applications/{id}/auto-audit` - 自动审核
- `POST /api/degree/applications/{id}/college-review` - 学院审核
- `POST /api/degree/applications/{id}/university-review` - 学校审核
- `POST /api/degree/applications/batch-export-dbf` - 批量导出DBF

## 开发说明

### 后端开发
- 采用FastAPI框架，自动生成API文档
- 使用SQLAlchemy ORM进行数据库操作
- JWT Token认证机制
- 角色权限控制

### 前端开发
- Vue 3 Composition API
- Vuex进行状态管理
- Element Plus UI组件库
- 响应式设计，支持不同屏幕尺寸

## 注意事项

1. 生产环境部署时请修改`SECRET_KEY`
2. 数据库默认使用SQLite，生产环境建议使用MySQL或PostgreSQL
3. 文件上传大小限制可在Nginx或应用服务器配置中调整
4. 请定期备份数据库文件

## 许可证

MIT License
