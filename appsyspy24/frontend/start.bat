@echo off
echo ========================================
echo 房贷计算工具 - 前端启动脚本
echo ========================================
echo.

echo [1/2] 检查Node环境...
node --version
if errorlevel 1 (
    echo 错误: 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

echo.
echo [2/2] 安装依赖并启动H5开发服务...
npm install
npm run dev:h5

pause
