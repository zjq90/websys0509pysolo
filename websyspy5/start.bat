
@echo off
chcp 65001 >nul
echo ========================================
echo     研究生学位管理系统 - 启动脚本
echo ========================================
echo.

echo [1/4] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)
echo Python环境检查通过
echo.

echo [2/4] 检查Node.js环境...
node --version >nul 2>&1
if errorlevel 1 (
    echo 警告: 未找到Node.js，将无法启动前端
    set NODE_FOUND=0
) else (
    echo Node.js环境检查通过
    set NODE_FOUND=1
)
echo.

echo [3/4] 启动后端服务...
cd backend
if not exist "venv" (
    echo 正在创建Python虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境并安装依赖...
call venv\Scripts\activate.bat
pip install -r requirements.txt >nul 2>&1

echo 初始化数据库和测试数据...
python init_data.py

echo.
echo 启动后端API服务 (http://localhost:8000)...
echo API文档: http://localhost:8000/docs
echo.

start cmd /k "cd backend && venv\Scripts\activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000"

if %NODE_FOUND% equ 1 (
    echo.
    echo [4/4] 启动前端服务...
    cd ..\frontend
    if not exist "node_modules" (
        echo 正在安装前端依赖...
        call npm install
    )
    
    echo 启动前端服务 (http://localhost:3000)...
    start cmd /k "cd frontend && npm run serve"
)

echo.
echo ========================================
echo 系统启动中，请稍候...
echo ========================================
echo.
echo 后端地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
if %NODE_FOUND% equ 1 (
    echo 前端地址: http://localhost:3000
)
echo.
echo 默认账号:
echo   管理员: admin / admin123
echo   学生: zhangsan / 123456
echo.
pause
