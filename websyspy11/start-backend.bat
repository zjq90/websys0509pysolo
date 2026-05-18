@echo off
chcp 65001 >nul
echo ========================================
echo     研究生考勤管理系统 - 后端启动
echo ========================================
echo.

cd /d "%~dp0backend"

if not exist "database\attendance.db" (
    echo [1/3] 正在初始化数据库...
    python database\init_db.py
    if %errorlevel% neq 0 (
        echo 数据库初始化失败！
        pause
        exit /b 1
    )
    echo 数据库初始化成功！
) else (
    echo [1/3] 数据库已存在，跳过初始化
)

echo.
echo [2/3] 检查Python依赖...
pip show fastapi >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装依赖包...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo 依赖安装失败！
        pause
        exit /b 1
    )
) else (
    echo 依赖已安装
)

echo.
echo [3/3] 启动后端服务...
echo.
echo ========================================
echo  后端服务启动成功！
echo  服务地址: http://localhost:8000
echo  API文档: http://localhost:8000/docs
echo ========================================
echo.
echo 按 Ctrl+C 停止服务
echo.

python main.py

pause
