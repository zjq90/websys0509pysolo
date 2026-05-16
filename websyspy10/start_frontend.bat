
@echo off
echo ========================================
echo 研究生后台管理系统 - 前端启动脚本
echo ========================================
echo.

cd /d "%~dp0frontend"

echo [1/2] 检查Node.js环境...
node --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

echo.
echo [2/2] 安装依赖包...
call npm install

echo.
echo ========================================
echo 依赖安装完成！
echo 正在启动前端服务...
echo 服务地址: http://localhost:3000
echo ========================================
echo.
call npm run serve

pause
