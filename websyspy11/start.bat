@echo off
chcp 65001 >nul
title 研究生考勤管理系统
echo ========================================
echo     研究生考勤管理系统
echo ========================================
echo.
echo 请选择启动选项:
echo [1] 启动后端服务 (FastAPI)
echo [2] 初始化数据库
echo [3] 退出
echo.
set /p choice=请输入选项编号: 

if "%choice%"=="1" (
    echo.
    echo 正在启动后端服务...
    cd backend
    if not exist "database\attendance.db" (
        echo 数据库不存在，先初始化数据库...
        python database\init_db.py
    )
    echo 后端服务将在 http://localhost:8000 启动
    echo API文档: http://localhost:8000/docs
    echo.
    python main.py
) else if "%choice%"=="2" (
    echo.
    echo 正在初始化数据库...
    cd backend
    if exist "database\attendance.db" (
        del "database\attendance.db"
    )
    python database\init_db.py
    echo.
    echo 数据库初始化完成！
    echo 默认管理员账号: admin / admin123
    echo 测试学生账号: student001 - student010 / 123456
    pause
) else (
    echo 退出...
    exit
)
