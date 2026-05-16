
@echo off
echo ========================================
echo 研究生后台管理系统 - 后端启动脚本
echo ========================================
echo.

cd /d "%~dp0backend"

echo [1/3] 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.9+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装依赖包...
pip install -r requirements.txt

echo.
echo [3/3] 初始化数据库...
python init_db.py

echo.
echo ========================================
echo 数据库初始化完成！
echo 默认账号: admin / admin123
echo ========================================
echo.
echo 正在启动后端服务...
echo 服务地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo.
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
