@echo off
echo ========================================
echo 研究生管理系统 - 后端启动
echo ========================================
echo.

cd /d "%~dp0backend"

echo 检查Python环境...
python --version
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo 检查虚拟环境...
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境...
call venv\Scripts\activate.bat

echo.
echo 安装依赖...
pip install -r requirements.txt

echo.
echo 初始化数据库...
python init_data.py

echo.
echo ========================================
echo 启动后端服务...
echo 后端API地址: http://localhost:8000
echo API文档地址: http://localhost:8000/docs
echo ========================================
echo.

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause
