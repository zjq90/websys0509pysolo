@echo off
chcp 65001 >nul
echo ========================================
echo    研究生管理系统 - PC前端启动脚本
echo ========================================
echo.

cd /d "%~dp0frontend-pc"

echo [1/2] 检查Node.js环境...
node --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Node.js，请先安装Node.js
    pause
    exit /b 1
)

if not exist "node_modules" (
    echo [2/2] 安装依赖...
    npm install
) else (
    echo [2/2] 依赖已安装，跳过...
)

echo.
echo ========================================
echo  PC前端服务即将启动...
echo  访问地址：http://localhost:5173
echo ========================================
echo.

npm run dev

pause
