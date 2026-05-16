@echo off
echo ========================================
echo 研究生后台管理系统 - 后端启动脚本
echo ========================================

cd backend

if not exist venv (
    echo 创建虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境...
call venv\Scripts\activate

echo 安装依赖...
pip install -r requirements.txt

echo 初始化数据库...
python init_data.py

echo.
echo ========================================
echo 后端服务即将启动...
echo 访问地址: http://localhost:8000
echo API 文档: http://localhost:8000/docs
echo ========================================
echo.

uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause
