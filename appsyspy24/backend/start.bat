@echo off
echo ========================================
echo 房贷计算工具 - 后端启动脚本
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
echo [2/3] 安装依赖包...
pip install flask flask-cors flask-sqlalchemy requests python-dateutil -q
if errorlevel 1 (
    echo 警告: 部分依赖可能安装失败，请手动执行: pip install -r requirements.txt
)

echo.
echo [3/3] 启动Flask服务...
echo 服务地址: http://localhost:5000
echo 按 Ctrl+C 停止服务
echo.
python run.py

pause
