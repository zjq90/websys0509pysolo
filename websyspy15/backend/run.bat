@echo off
echo ========================================
echo 博士后在站成果管理系统 - 后端启动
echo ========================================

echo.
echo [1/3] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo 警告: 依赖安装可能存在问题，尝试继续...
)

echo.
echo [3/3] 初始化数据库（首次运行）...
python init_data.py

echo.
echo ========================================
echo 启动服务器...
echo API文档地址: http://localhost:8081/api/docs
echo ========================================
python -m uvicorn app.main:app --host 0.0.0.0 --port 8081 --reload

pause
