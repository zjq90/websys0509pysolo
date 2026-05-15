@echo off
echo ========================================
echo 研究生管理系统 - PC前端启动脚本
echo ========================================
echo.

cd /d "%~dp0frontend"

echo [1/2] 检查Node.js环境...
node --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Node.js，请先安装Node.js
    pause
    exit /b 1
)

echo.
echo [2/2] 安装依赖并启动开发服务器...
if not exist "node_modules" (
    echo 正在安装依赖包...
    npm install
)

echo.
echo ========================================
echo 启动PC前端开发服务器...
echo 服务地址: http://localhost:3000
echo ========================================
echo.

npm run dev

pause
