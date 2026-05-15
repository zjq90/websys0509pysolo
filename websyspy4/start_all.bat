@echo off
echo ========================================
echo 研究生管理系统 - 一键启动脚本
echo ========================================
echo.

echo 启动后端服务...
start "后端服务" cmd /k call "%~dp0start_backend.bat"

echo 等待后端启动...
timeout /t 5 /nobreak >nul

echo.
echo 启动PC前端服务...
start "PC前端服务" cmd /k call "%~dp0start_frontend.bat"

echo.
echo ========================================
echo 服务启动中，请稍候...
echo.
echo 后端地址: http://localhost:8000
echo PC前端地址: http://localhost:3000
echo API文档: http://localhost:8000/docs
echo ========================================
echo.
echo 提示: 移动端需要使用HBuilderX打开mobile目录运行
echo.

pause
