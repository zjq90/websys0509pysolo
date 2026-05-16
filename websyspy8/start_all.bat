@echo off
echo ========================================
echo 研究生管理系统 - 一键启动
echo ========================================
echo.

cd /d "%~dp0"

echo [1/2] 启动后端服务...
start "Backend" cmd /k start_backend.bat

timeout /t 5 /nobreak >nul

echo.
echo [2/2] 启动前端服务...
start "Frontend" cmd /k start_frontend.bat

echo.
echo ========================================
echo 启动完成！
echo 后端API: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo PC前端: http://localhost:3000
echo ========================================
echo.
echo 请稍候，服务正在启动中...
pause
