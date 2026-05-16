@echo off
echo ========================================
echo 研究生管理系统 - 前端启动
echo ========================================
echo.

cd /d "%~dp0frontend"

echo 检查Node.js环境...
node --version
if errorlevel 1 (
    echo [错误] 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

echo.
echo 检查npm环境...
npm --version

echo.
echo 安装依赖...
if not exist "node_modules" (
    npm install
)

echo.
echo ========================================
echo 启动前端服务...
echo 前端地址: http://localhost:3000
echo ========================================
echo.

npm run dev

pause
