# 房贷计算工具 App

一个功能完整的房贷计算工具，帮助购房刚需族、改善型购房者、房产投资者优化贷款和还款计划。

## 功能特性

### 1. 智能贷款计算器
- **贷款类型支持**：商业贷款、公积金贷款、组合贷款
- **还款方式**：等额本息、等额本金，支持自定义还款周期（按月、按季、按半年、按年）
- **利率配置**：内置LPR数据、自动匹配公积金利率、手动输入或月供反推利率
- **高级计算**：
  - 提前还款模拟（节省利息、缩短年限）
  - 利率调整模拟（LPR变动影响）
  - 税费估算（契税、维修基金等）

### 2. 方案对比与分析
- **多方案并行对比**：保存多种贷款方案，对比总利息、月供压力
- **可视化报表**：
  - 饼图：本金与利息比例
  - 柱状图：每月还款构成
  - 累计曲线：已还本金、利息、剩余本金

### 3. 还款管理助手
- **还款日历**：生成未来还款日程表
- **提醒功能**：还款日前发送通知
- **实际记录追踪**：记录实际还款，支持更新剩余计划

## 项目结构

```
solocodopyhton/v24/appsyspy24/
├── backend/                          # 后端 Python + Flask
│   ├── run.py                        # 启动入口
│   ├── requirements.txt              # 依赖包
│   ├── seed_data.py                  # 测试数据脚本
│   └── app/
│       ├── __init__.py               # Flask应用初始化
│       ├── models/                   # 数据库模型
│       │   └── models.py
│       ├── api/                      # API接口
│       │   ├── loan.py               # 贷款计算
│       │   ├── scheme.py             # 方案管理
│       │   ├── repayment.py          # 还款管理
│       │   ├── lpr.py                # LPR利率
│       │   └── tax.py                # 税费计算
│       ├── calculators/              # 核心计算模块
│       │   ├── loan_calculator.py    # 贷款计算
│       │   └── tax_calculator.py     # 税费计算
│       └── utils/                    # 工具函数
│           └── lpr_helper.py         # LPR工具
└── frontend/                         # 前端 UniApp
    ├── App.vue
    ├── main.js
    ├── pages.json
    ├── package.json
    ├── vite.config.js
    ├── pages/                        # 页面
    │   ├── calculator/               # 贷款计算器
    │   ├── compare/                  # 方案对比
    │   ├── repayment/                # 还款管理
    │   ├── tax/                      # 税费估算
    │   └── lpr/                      # LPR利率
    ├── utils/
    │   └── api.js                    # API封装
    └── static/styles/
        └── common.css                # 公共样式
```

## 后端快速启动

```bash
cd backend

# 安装依赖
pip install flask flask-cors flask-sqlalchemy requests python-dateutil

# 生成测试数据（可选）
python seed_data.py

# 启动服务
python run.py
```

服务启动后访问：http://localhost:5000

### API 接口列表

#### 贷款计算
- `POST /api/loan/calculate` - 计算贷款
- `POST /api/loan/prepayment` - 提前还款模拟
- `POST /api/loan/rate_adjust` - 利率调整模拟
- `POST /api/loan/reverse_rate` - 反推利率
- `POST /api/loan/summary` - 贷款汇总

#### 方案管理
- `GET /api/scheme/` - 获取方案列表
- `POST /api/scheme/` - 创建方案
- `GET /api/scheme/:id` - 获取方案详情
- `DELETE /api/scheme/:id` - 删除方案
- `POST /api/scheme/compare` - 方案对比
- `GET /api/scheme/report/:id` - 方案报表

#### 还款管理
- `GET /api/repayment/calendar/:id` - 还款日历
- `GET /api/repayment/calendar/:id/:year` - 指定年份日历
- `GET /api/repayment/reminders/:id` - 提醒列表
- `POST /api/repayment/reminders` - 设置提醒
- `GET /api/repayment/reminders/check` - 检查提醒
- `GET /api/repayment/actual/:id` - 实际记录
- `POST /api/repayment/actual` - 添加记录
- `GET /api/repayment/progress/:id` - 还款进度
- `POST /api/repayment/recalculate/:id` - 重新计算

#### LPR利率
- `GET /api/lpr/latest` - 最新LPR
- `GET /api/lpr/history` - LPR历史
- `POST /api/lpr/update` - 更新LPR
- `POST /api/lpr/match` - 智能匹配利率

#### 税费计算
- `POST /api/tax/estimate` - 估算税费
- `GET /api/tax/history` - 历史记录

## 前端启动

```bash
cd frontend

# 安装依赖
npm install

# H5开发
npm run dev:h5

# 微信小程序
npm run dev:mp-weixin
```

## 技术栈

**后端**：
- Flask 3.0 + Flask-CORS
- Flask-SQLAlchemy + SQLite
- python-dateutil

**前端**：
- UniApp (Vue3)
- Vite
- 支持 H5 / 微信小程序 / App

## 数据库表结构

- `lpr_data` - LPR利率数据
- `loan_scheme` - 贷款方案
- `repayment_record` - 还款计划记录
- `actual_repayment` - 实际还款记录
- `repayment_reminder` - 还款提醒
- `prepayment_simulation` - 提前还款模拟
- `rate_adjustment_simulation` - 利率调整模拟
- `tax_estimation` - 税费估算记录
