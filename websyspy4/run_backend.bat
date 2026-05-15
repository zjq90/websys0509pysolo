@echo off
cd /d "%~dp0backend"

echo 正在初始化数据库...
python init_db.py

echo.
echo 启动后端服务...
echo 服务地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
