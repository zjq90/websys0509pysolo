# 研究生管理系统

基于 Python + FastAPI + SQLite + Vue + UniApp 的研究生管理系统，实现导师管理、师生互选、答辩管理等核心功能。

## 技术栈

### 后端
- **Python 3.8+**
- **FastAPI**: Web框架
- **SQLAlchemy**: ORM框架
- **SQLite**: 数据库
- **Pydantic**: 数据验证
- **JWT**: 身份认证

### PC前端
- **Vue 3**: 前端框架
- **Vite**: 构建工具
- **Vue Router**: 路由管理
- **Pinia**: 状态管理
- **Element Plus**: UI组件库
- **Axios**: HTTP客户端

### 移动端
- **UniApp**: 跨平台框架
- **Vue 2/3**: 前端框架
- **Uni-UI**: UI组件库

## 项目结构

```
websyspy4/
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py     # 数据库配置
│   │   ├── models.py       # 数据模型
│   │   ├── schemas.py      # Pydantic模式
│   │   ├── auth.py         # 认证模块
│   │   ├── crud.py         # CRUD操作
│   │   ├── main.py         # 主应用入口
│   │   └── routers/        # 路由模块
│   ├── init_data.py        # 测试数据生成
│   └── requirements.txt    # 依赖包
├── frontend/                # PC前端项目
│   ├── src/
│   │   ├── views/          # 页面组件
│   │   ├── router/         # 路由配置
│   │   ├── stores/         # 状态管理
│   │   ├── utils/          # 工具函数
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── mobile/                  # 移动端项目
│   ├── pages/              # 页面文件
│   ├── common/             # 公共样式
│   ├── utils/              # 工具函数
│   ├── App.vue
│   ├── main.js
│   ├── pages.json
│   └── manifest.json
├── start_backend.bat       # 后端启动脚本
├── start_frontend.bat      # PC前端启动脚本
└── start_all.bat           # 一键启动脚本
```

## 功能模块

### 1. 导师管理
- 导师遴选与基本信息维护
- 导师对所带学生的管理
- 师生关系管理
- 导师岗位评价
- 导师风采展示

### 2. 师生互选管理
- 设定互选自动开始和截止时间
- 在时间范围内自动开启/关闭
- 设定参选导师和参选学生
- 导师审核后，院系/研究生院二次审核
- 统计导师学生关系

### 3. 答辩管理
- 预答辩和正式答辩流程管理
- 论文答辩建立与过程记录
- 结果录入与学位信息打印
- 学生在线申请、导师审核

## 快速启动

### 环境要求
- Python 3.8 或更高版本
- Node.js 16 或更高版本
- HBuilderX（用于移动端开发）

### 启动方式

#### 方式一：一键启动（推荐）
```bash
# Windows
双击运行 start_all.bat
```

#### 方式二：分别启动

**启动后端**
```bash
# Windows
双击运行 start_backend.bat

# 或手动执行
cd backend
pip install -r requirements.txt
python init_data.py
uvicorn app.main:app --reload --port 8000
```

**启动PC前端**
```bash
# Windows
双击运行 start_frontend.bat

# 或手动执行
cd frontend
npm install
npm run dev
```

**启动移动端**
1. 使用 HBuilderX 打开 `mobile` 目录
2. 点击 "运行" -> "运行到浏览器" 或 "运行到手机模拟器"

### 访问地址
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs
- **PC前端**: http://localhost:3000

## 测试账号

系统初始化时会自动创建以下测试账号：

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | 123456 | 系统管理员，拥有全部权限 |
| 导师 | teacher1 | 123456 | 导师账号 |
| 导师 | teacher2 | 123456 | 导师账号 |
| 学生 | student1 | 123456 | 学生账号 |
| 学生 | student2 | 123456 | 学生账号 |

## 功能测试指南

### 1. 管理员功能测试
1. 使用 admin/123456 登录系统
2. 进入 "用户管理"，查看和操作用户
3. 进入 "院系管理"，添加/修改院系信息
4. 进入 "导师列表"，查看和管理导师信息
5. 进入 "学生列表"，查看和管理学生信息
6. 进入 "互选管理"，创建和管理互选批次
7. 进入 "答辩管理"，审核答辩申请

### 2. 导师功能测试
1. 使用 teacher1/123456 登录系统
2. 查看个人信息，修改基本资料
3. 查看我的学生列表
4. 审核学生的导师申请
5. 审核学生的答辩申请
6. 查看导师风采展示

### 3. 学生功能测试
1. 使用 student1/123456 登录系统
2. 查看导师列表，浏览导师详情
3. 在有效批次内申请导师
4. 查看我的申请状态
5. 提交答辩申请（预答辩/正式答辩）
6. 查看我的答辩记录

### 4. 移动端测试
1. 使用 HBuilderX 运行移动端项目
2. 测试登录功能
3. 测试导师列表浏览和详情查看
4. 测试导师申请功能
5. 测试答辩申请功能
6. 测试个人中心功能

## API接口说明

### 认证接口
- `POST /auth/login` - 用户登录
- `POST /auth/register` - 用户注册
- `GET /auth/me` - 获取当前用户信息

### 用户接口
- `GET /users` - 获取用户列表
- `POST /users` - 创建用户
- `GET /users/{id}` - 获取用户详情
- `PUT /users/{id}` - 更新用户信息
- `DELETE /users/{id}` - 删除用户

### 院系接口
- `GET /departments` - 获取院系列表
- `POST /departments` - 创建院系

### 导师接口
- `GET /supervisors` - 获取导师列表
- `GET /supervisors/{id}` - 获取导师详情

### 学生接口
- `GET /students` - 获取学生列表
- `GET /students/{id}` - 获取学生详情

### 师生互选接口
- `GET /selection/schedules` - 获取互选批次列表
- `POST /selection/schedules` - 创建互选批次
- `GET /selection/applications` - 获取申请列表
- `POST /selection/applications` - 提交导师申请
- `PUT /selection/applications/{id}/supervisor-approve` - 导师审核
- `PUT /selection/applications/{id}/admin-approve` - 管理员审核

### 答辩管理接口
- `GET /defenses` - 获取答辩列表
- `POST /defenses` - 提交答辩申请
- `PUT /defenses/{id}/supervisor-approve` - 导师审核
- `PUT /defenses/{id}/admin-approve` - 管理员审核
- `PUT /defenses/{id}/result` - 录入答辩结果

## 开发说明

### 后端开发
- 数据库模型定义在 `backend/app/models.py`
- API路由定义在 `backend/app/routers/` 目录
- CRUD操作定义在 `backend/app/crud.py`
- 数据验证模式定义在 `backend/app/schemas.py`

### PC前端开发
- 页面组件在 `frontend/src/views/` 目录
- 路由配置在 `frontend/src/router/index.js`
- 状态管理在 `frontend/src/stores/` 目录
- API请求封装在 `frontend/src/utils/request.js`

### 移动端开发
- 页面组件在 `mobile/pages/` 目录
- 路由配置在 `mobile/pages.json`
- API请求封装在 `mobile/utils/request.js`

## 常见问题

### 1. 后端启动失败
- 检查Python版本是否满足要求
- 检查8000端口是否被占用
- 查看控制台错误信息，安装缺少的依赖包

### 2. 前端启动失败
- 检查Node.js版本是否满足要求
- 检查5173端口是否被占用
- 删除 `node_modules` 目录后重新 `npm install`

### 3. 数据库问题
- 删除 `backend/test.db` 文件
- 重新运行 `python init_data.py` 重新初始化数据库

### 4. 移动端运行问题
- 确保HBuilderX已正确安装
- 检查后端服务是否正常启动
- 检查API地址配置是否正确

## 许可证

MIT License
