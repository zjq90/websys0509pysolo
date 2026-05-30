# 双色球预测APP

基于Python + Vue + UniApp技术栈开发的双色球预测娱乐应用，采用曼德尔"组合冷凝"核心算法。

## 📁 项目结构

```
appsyspy25/
├── backend/                 # Python后端
│   ├── app/
│   │   ├── algorithms/      # 核心算法模块
│   │   │   └── mandel_algorithm.py    # 曼德尔组合冷凝算法
│   │   ├── models/          # 数据模型
│   │   │   └── database.py  # SQLite数据库操作
│   │   ├── services/        # 业务逻辑层
│   │   │   └── lottery_service.py
│   │   ├── api.py           # API路由
│   │   └── __init__.py
│   ├── data/                # 数据库文件目录
│   ├── tests/               # 测试目录
│   ├── run.py               # 启动入口
│   └── requirements.txt     # Python依赖
│
├── frontend/                # Vue管理后台
│   ├── src/
│   │   ├── views/           # 页面组件
│   │   │   ├── Home.vue     # 号码生成页
│   │   │   ├── History.vue  # 历史记录页
│   │   │   ├── Science.vue  # 科普故事页
│   │   │   └── Settings.vue # 设置页
│   │   ├── api/             # API封装
│   │   ├── router/          # 路由配置
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
└── uniapp/                  # UniApp移动端
    ├── pages/               # 页面目录
    │   ├── index/           # 号码生成页
    │   ├── history/         # 历史记录页
    │   ├── science/         # 科普故事页
    │   └── settings/        # 设置页
    ├── utils/               # 工具类
    ├── static/              # 静态资源
    ├── pages.json           # 页面配置
    ├── manifest.json        # 应用配置
    ├── App.vue
    └── main.js
```

## 🚀 快速开始

### 后端启动

1. 进入后端目录
```bash
cd backend
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 启动服务
```bash
python run.py
```

服务将在 `http://localhost:5000` 启动

### API接口

- `GET /api/health` - 健康检查
- `POST /api/predict/generate` - 生成预测号码
- `GET /api/history` - 获取历史开奖数据
- `POST /api/history/import` - 导入开奖数据
- `POST /api/history/update` - 更新最新开奖数据
- `GET /api/predictions` - 获取预测记录
- `POST /api/predictions/:id/check` - 检测命中情况
- `GET /api/statistics` - 获取统计数据
- `POST /api/combinations/export` - 导出候选组合
- `GET /api/info/mandel` - 获取曼德尔算法信息

### Vue前端启动

1. 进入前端目录
```bash
cd frontend
```

2. 安装依赖
```bash
npm install
```

3. 启动开发服务
```bash
npm run dev
```

访问 `http://localhost:3000`

### UniApp移动端

使用HBuilderX导入uniapp目录，选择运行到对应平台（浏览器、小程序、APP）

## 🎯 核心功能

### 1. 曼德尔组合冷凝算法
- 将6个红球压缩锁定5个大概率组合
- 基于斐波那契数列的数字挑选规则
- 历史数据频率特征分析

### 2. 压缩组合生成
- **轻度压缩**：保留约1万组组合
- **深度压缩**：保留约3000组组合
- 支持导出所有候选组合（CSV格式）

### 3. 号码生成
- 随机生成1-10组推测号码
- 红球蓝球颜色区分显示
- 支持手动调整单个号码

### 4. 数据管理
- 内置基础历史数据库（10期示例数据）
- 支持手动导入开奖数据
- 提供在线更新入口（一键同步最新结果）

### 5. 历史记录
- 自动保存每次生成的预测号码
- 标注生成时间
- 对比历史开奖结果，自动检测命中情况
- 统计命中红球/蓝球数量

### 6. 科普教育
- 曼德尔中奖故事介绍
- 算法原理解析
- 双色球真实中奖概率说明
- 理性购彩提示

## ⚠️ 免责声明

本应用仅供娱乐和算法学习用途：

1. **彩票本质是随机概率事件**，没有任何算法可以保证中奖
2. 双色球一等奖中奖概率约为 **1/1772万**
3. 本应用的预测结果**不构成任何购彩建议**
4. 请**理性购彩，量力而行**

## 🔧 技术栈

**后端**
- Python 3.8+
- Flask 3.0
- SQLite
- NumPy / Pandas

**前端**
- Vue 3
- Vite
- Element Plus
- Vue Router

**移动端**
- UniApp
- Vue 3
- 支持多端编译（H5、小程序、APP）

## 📊 中奖概率参考

| 奖项 | 中奖条件 | 中奖概率 |
|------|----------|----------|
| 一等奖 | 6红+1蓝 | 1/17,721,088 |
| 二等奖 | 6红 | 1/1,181,406 |
| 三等奖 | 5红+1蓝 | 1/109,389 |
| 四等奖 | 5红 或 4红+1蓝 | 1/2,302 |
| 五等奖 | 4红 或 3红+1蓝 | 1/129 |
| 六等奖 | 蓝球 | 1/17 |

## 📝 License

MIT License - 仅供学习交流使用
