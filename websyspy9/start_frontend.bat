@echo off
echo ========================================
echo 研究生后台管理系统 - 前端启动脚本
echo ========================================

cd frontend

echo 检查 Node.js 环境...
node --version
if errorlevel 1 (
    echo 错误: 未检测到 Node.js，请先安装 Node.js
    pause
    exit /b 1
)

echo.
echo 安装依赖...
if not exist node_modules (
    npm install
)

echo.
echo ========================================
echo 前端服务即将启动...
echo 访问地址: http://localhost:8080
echo ========================================
echo.

npm run serve

pause
