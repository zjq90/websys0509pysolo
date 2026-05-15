# 研究生管理系统 - 手机端（UniApp）

## 项目简介

基于 UniApp + Vue3 + Vuex 开发的研究生管理系统手机端，支持学生端和管理端功能。

## 技术栈

- **框架**: UniApp
- **前端框架**: Vue 3
- **状态管理**: Vuex
- **网络请求**: uni.request
- **UI组件**: 内置Uni组件

## 功能模块

### 学生端功能
1. **培养方案** - 查看专业培养方案
2. **个人培养计划** - 查看和制定个人学习计划
3. **成绩查询** - 查看课程成绩和联合培养成绩
4. **论文管理** - 论文开题、中期检查、进度跟踪
5. **导师评价** - 查看导师评价和互评活动

### 管理端功能
1. **培养方案管理** - 培养方案的增删改查
2. **成绩管理** - 成绩录入、编辑、发布、导入
3. **论文审核** - 论文开题、中期检查、答辩审核

## 目录结构

```
mobile/
├── pages/                  # 页面目录
│   ├── login/             # 登录页
│   ├── index/             # 首页
│   ├── profile/           # 个人中心
│   ├── student/           # 学生端页面
│   │   ├── training-plan.vue    # 培养方案
│   │   ├── personal-plan.vue    # 个人培养计划
│   │   ├── grades.vue            # 成绩查询
│   │   ├── thesis.vue            # 论文管理
│   │   └── evaluation.vue        # 导师评价
│   └── admin/             # 管理端页面
│       ├── training-programs.vue  # 培养方案管理
│       ├── grades-manage.vue      # 成绩管理
│       └── thesis-review.vue    # 论文审核
├── store/                # Vuex状态管理
│   └── index.js
├── utils/                # 工具函数
│   └── request.js       # 网络请求封装
├── pages.json           # 页面配置
├── manifest.json        # 应用配置
├── App.vue              # 应用入口
├── main.js              # 主入口文件
└── vite.config.js       # Vite配置
```

## 运行方式

### H5端运行

1. 安装依赖
```bash
cd mobile
npm install
```

2. 启动开发服务器
```bash
npm run dev:h5
```

3. 访问 http://localhost:3001

### 微信小程序运行

1. 安装依赖
```bash
cd mobile
npm install
```

2. 编译为微信小程序
```bash
npm run dev:mp-weixin
```

3. 使用微信开发者工具打开 `dist/dev/mp-weixin` 目录

### APP端运行

1. 安装依赖
```bash
cd mobile
npm install
```

2. 编译为APP
```bash
npm run dev:app
```

3. 使用HBuilderX运行到手机或模拟器

## API对接说明

### 后端API地址

默认后端API地址：http://localhost:8000

配置文件位置：`utils/request.js`

### API列表

| 模块 | 接口 | 说明 |
|------|------|------|
| 认证 | POST /api/auth/login | 登录 |
| | GET /api/auth/me | 获取当前用户信息 |
| 培养方案 | GET /api/training-programs | 获取培养方案列表 |
| | GET /api/training-programs/:id | 获取培养方案详情 |
| 个人计划 | GET /api/personal-plans/my | 获取个人培养计划 |
| | POST /api/personal-plans | 创建个人培养计划 |
| | PUT /api/personal-plans/:id | 更新个人培养计划 |
| 成绩 | GET /api/grades/my | 获取个人成绩 |
| | GET /api/grades | 获取所有成绩（管理端） |
| | PUT /api/grades/:id | 更新成绩 |
| 论文 | GET /api/theses/my | 获取个人论文 |
| | GET /api/theses | 获取所有论文（管理端） |
| | POST /api/theses | 创建论文 |
| | PUT /api/theses/:id | 更新论文 |
| 评价 | GET /api/evaluations/my | 获取个人评价 |
| 联合培养 | GET /api/joint-training/my-courses | 获取联合培养课程成绩 |

## 测试账号

### 学生账号
- 用户名：zhangsan
- 密码：123456

### 管理员账号
- 用户名：admin
- 密码：123456

### 导师账号
- 用户名：teacher1
- 密码：123456

## 注意事项

1. 确保后端服务已启动并正常运行
2. 首次运行需要先安装依赖
3. 微信小程序需要在微信开发者工具中配置合法域名
4. APP端需要使用HBuilderX进行云打包或本地打包

## 开发说明

### 新增页面

1. 在 `pages/` 目录下创建页面文件
2. 在 `pages.json` 中配置页面路由
3. 如果需要tabbar，在 `pages.json` 的 `tabBar` 中配置

### 状态管理

使用 Vuex 进行状态管理，在 `store/index.js` 中定义状态、mutations、actions 和 getters。

### 网络请求

使用封装的 request 工具函数，在 `utils/request.js` 中配置，支持请求拦截、响应拦截和统一错误处理。

## 功能演示

### 学生端功能演示
1. 登录系统，选择学生身份
2. 查看培养方案和课程设置
3. 查看个人成绩，包括联合培养课程成绩
4. 提交论文开题报告，查看论文审核进度
5. 查看导师评价，参与互评活动

### 管理端功能演示
1. 登录系统，选择管理员身份
2. 管理培养方案，新增、编辑、删除培养方案
3. 管理学生成绩，支持Excel导入、批量发布
4. 审核学生论文，通过或驳回论文申请

## 许可证

MIT License
