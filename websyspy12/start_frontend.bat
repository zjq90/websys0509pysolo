@echo off
echo ========================================
echo 博士后招录管理系统 - 前端启动脚本
echo ========================================
echo.

cd frontend

echo [1/3] 检查Node.js环境...
node --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装依赖...
call npm install

echo.
echo [3/3] 启动前端服务...
echo 服务地址: http://localhost:5173
echo.
call npm run dev

pause
