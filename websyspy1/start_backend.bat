@echo off
chcp 65001 >nul
echo ========================================
echo    研究生管理系统 - 后端启动脚本
echo ========================================
echo.

cd /d "%~dp0backend"

if not exist "venv" (
    echo [1/3] 创建Python虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo 错误：创建虚拟环境失败，请确保已安装Python
        pause
        exit /b 1
    )
)

echo [2/3] 激活虚拟环境并安装依赖...
call venv\Scripts\activate.bat
pip install -r requirements.txt

echo.
echo [3/3] 初始化数据库和测试数据...
python init_data.py

echo.
echo ========================================
echo  后端服务即将启动...
echo  访问地址：http://localhost:8000
echo  API文档：http://localhost:8000/docs
echo ========================================
echo.

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause
