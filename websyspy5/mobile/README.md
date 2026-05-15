
# 研究生学位管理系统 - 移动端

基于 UniApp + Vue3 + Pinia 开发的研究生学位管理系统移动端应用，支持 H5、微信小程序、App 多端部署。

## 技术栈

- **框架**: UniApp 3.0 (Vue3)
- **状态管理**: Pinia
- **样式**: SCSS
- **构建工具**: Vite

## 功能模块

### 学生端

1. **首页**
   - 数据统计展示
   - 快捷功能入口
   - 最近动态列表

2. **论文管理**
   - 论文列表查看
   - 论文上传提交
   - 审核状态追踪
   - 论文详情查看

3. **查重管理**
   - 查重申请提交
   - 查重进度追踪
   - 查重报告查看
   - 查重结果上传

4. **科研成果**
   - 成果列表查看（论文、著作、专利、获奖、会议）
   - 成果添加编辑
   - 审核状态查看

5. **学位申请**
   - 学位申请提交
   - 申请条件检查
   - 审核进度追踪
   - 申请状态查看

6. **个人中心**
   - 个人信息展示
   - 数据统计
   - 密码修改
   - 消息通知
   - 关于系统

### 管理端

1. **学生管理**
   - 学生列表查看
   - 学生信息编辑
   - 学生状态管理
   - 搜索筛选功能

2. **论文审核**
   - 待审核论文列表
   - 论文详情查看
   - 审核操作（通过/退回）
   - 审核统计展示

3. **学位审核**
   - 学位申请列表
   - 学院/学校审核
   - 审核进度追踪
   - 审核统计展示

## 项目结构

```
mobile/
├── pages/                      # 页面目录
│   ├── login/                  # 登录页
│   ├── index/                  # 首页
│   ├── thesis/                 # 论文管理
│   │   ├── list.vue
│   │   └── detail.vue
│   ├── plagiarism/             # 查重管理
│   │   └── list.vue
│   ├── achievements/           # 科研成果
│   │   └── list.vue
│   ├── degree/                 # 学位申请
│   │   └── apply.vue
│   ├── profile/                # 个人中心
│   │   └── profile.vue
│   └── admin/                  # 管理端页面
│       ├── students.vue
│       ├── thesis-review.vue
│       └── degree-review.vue
├── stores/                     # Pinia 状态管理
│   └── user.js
├── utils/                      # 工具函数
│   ├── request.js              # 网络请求封装
│   └── api.js                   # API 接口封装
├── styles/                     # 公共样式
│   └── common.scss
├── static/                     # 静态资源
├── App.vue                     # 应用入口
├── main.js                     # 主入口文件
├── pages.json                  # 页面配置
├── manifest.json               # 应用配置
├── vite.config.js              # Vite 配置
└── package.json                # 项目依赖
```

## 快速开始

### 环境要求

- Node.js >= 16.0.0
- npm 或 yarn

### 安装依赖

```bash
cd mobile
npm install
```

### 开发运行

#### H5 端

```bash
npm run dev:h5
```

#### 微信小程序

```bash
npm run dev:mp-weixin
```

然后在微信开发者工具中导入 `dist/dev/mp-weixin` 目录。

#### App 端

```bash
npm run dev:app
```

然后在 HBuilderX 中打开项目进行云打包或本地打包。

### 生产构建

#### H5 端

```bash
npm run build:h5
```

构建产物位于 `dist/build/h5` 目录。

#### 微信小程序

```bash
npm run build:mp-weixin
```

构建产物位于 `dist/build/mp-weixin` 目录。

#### App 端

```bash
npm run build:app
```

然后在 HBuilderX 中进行云打包。

## 后端接口对接

后端服务默认运行在 `http://localhost:8000`，API 前缀为 `/api`。

如需修改后端地址，请编辑 `utils/request.js` 文件中的 `BASE_URL` 常量。

## 注意事项

1. **微信小程序**
   - 需要在微信公众平台配置服务器域名
   - 图片、文件上传需要配置 uploadFile 合法域名

2. **App 端**
   - 需要配置 Manifest.json 中的应用信息
   - 打包时需要配置证书信息

3. **跨端兼容**
   - 使用条件编译处理各端差异
   - 避免使用平台专属 API，如需使用请做兼容处理

## 开发规范

1. 使用 Vue3 Composition API
2. 使用 rpx 作为尺寸单位，适配不同屏幕
3. 页面样式使用 scoped 隔离
4. 公共组件放在 components 目录
5. 状态管理使用 Pinia
6. 网络请求使用封装的 request 工具

## License

MIT
