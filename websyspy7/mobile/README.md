# 研究生管理系统 - UniApp 移动端

## 快速开始

### 方式一：使用 HBuilderX（推荐）

1. **下载安装 HBuilderX**
   - 访问：https://www.dcloud.io/hbuilderx.html
   - 下载并安装最新版本

2. **导入项目**
   - 打开 HBuilderX
   - 文件 → 导入 → 从本地目录导入
   - 选择 `mobile` 文件夹

3. **运行项目**
   - **H5 端**：运行 → 运行到浏览器 → Chrome
   - **微信小程序**：运行 → 运行到小程序模拟器 → 微信开发者工具
   - **App 端**：运行 → 运行到手机或模拟器

### 方式二：使用命令行（H5 端）

```bash
cd mobile
npm install
npm run dev:h5
```

## 项目结构

```
mobile/
├── pages/                # 页面目录
│   ├── index/            # 首页/仪表盘
│   ├── login/            # 登录页
│   ├── disciplines/      # 学科列表
│   ├── theses/           # 论文管理
│   ├── statistics/       # 数据统计
│   └── profile/          # 个人中心
├── static/               # 静态资源（图标等）
├── App.vue               # 应用入口
├── main.js               # 主入口文件
├── manifest.json         # 应用配置
├── pages.json            # 页面路由配置
└── package.json          # 项目配置
```

## 功能列表

- ✅ 用户登录（支持管理员/学生）
- ✅ 首页数据统计看板
- ✅ 学科管理（分类筛选、搜索）
- ✅ 论文管理（状态筛选）
- ✅ 数据统计可视化
- ✅ 个人中心
- ✅ 退出登录

## API 配置

默认 API 地址：`http://localhost:8000`

如需修改，请在各个页面的 `loadData` 方法中修改 API 地址。

## 注意事项

1. **确保后端服务已启动**
   - 先运行后端 FastAPI 服务
   - 访问：http://localhost:8000 确认服务正常

2. **跨域问题**
   - H5 端运行时可能会有跨域问题
   - 后端已配置 CORS 支持

3. **图标资源**
   - 当前项目使用 emoji 作为图标
   - 如需自定义图标，请在 `static` 目录下添加图标文件

4. **微信小程序**
   - 需要在微信开发者工具中配置
   - 确保 manifest.json 中配置了正确的 AppID

## 页面说明

### 登录页 (pages/login/login)
- 用户名密码登录
- 显示账号提示信息
- 登录成功后跳转到首页

### 首页 (pages/index/index)
- 数据统计卡片（学生数、学科数、论文数、待评审数）
- 快捷功能入口
- 最近论文列表

### 学科列表 (pages/disciplines/list)
- 学科类型筛选（全部/学术学科/专业学位）
- 搜索功能
- 显示重点学科标签

### 论文管理 (pages/theses/list)
- 论文状态筛选
- 显示论文状态标签
- 基本信息展示

### 数据统计 (pages/statistics/index)
- 核心数据看板
- 招生趋势柱状图
- 学科分布条形图

### 个人中心 (pages/profile/index)
- 用户头像展示
- 基本信息卡片
- 功能菜单
- 退出登录

## 技术栈

- **框架**：UniApp (Vue 2/3 兼容)
- **样式**：原生 CSS + rpx 单位
- **网络**：uni.request API
- **存储**：uni.storage API

## 常见问题

### Q: H5 端无法连接后端？
A: 检查后端服务是否启动，确认 API 地址正确，确保 CORS 配置正确。

### Q: 微信小程序无法登录？
A: 需要在微信开发者工具中关闭「不校验合法域名」选项，或配置合法域名。

### Q: 图标不显示？
A: 当前使用 emoji，如遇兼容性问题，请替换为 png 图标放在 static 目录。

## 更多文档

- UniApp 官方文档：https://uniapp.dcloud.net.cn/
- 后端 API 文档：http://localhost:8000/docs
