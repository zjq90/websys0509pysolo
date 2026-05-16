@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo ====================================
echo    研究生管理系统 - 启动脚本
echo ====================================
echo.

set "PROJECT_DIR=%~dp0"
set "BACKEND_DIR=%PROJECT_DIR%backend"
set "FRONTEND_DIR=%PROJECT_DIR%frontend"

echo [1/5] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python 3.8+
    pause
    exit /b 1
)
echo 完成
echo.

echo [2/5] 检查 Node.js 环境...
node --version >nul 2>&1
if errorlevel 1 (
    echo 警告: 未找到 Node.js，前端将无法运行
    echo 请安装 Node.js 16+ 以使用前端功能
) else (
    echo 完成
)
echo.

echo [3/5] 配置后端环境...
cd /d "%BACKEND_DIR%"
if not exist "venv" (
    echo 创建 Python 虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo 错误: 无法创建虚拟环境
        pause
        exit /b 1
    )
)

echo 激活虚拟环境并安装依赖...
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo 后端依赖安装完成
cd /d "%PROJECT_DIR%"
echo.

echo [4/5] 初始化数据库和测试数据...
cd /d "%BACKEND_DIR%"
call venv\Scripts\activate.bat
python init_data.py
if errorlevel 1 (
    echo 警告: 数据初始化可能有问题，请检查
)
cd /d "%PROJECT_DIR%"
echo 完成
echo.

echo [5/5] 启动服务...
echo.

echo 正在启动后端服务...
cd /d "%BACKEND_DIR%"
call venv\Scripts\activate.bat
start "后端服务 - http://localhost:8000" cmd /k "uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo 后端服务已启动
echo   服务地址: http://localhost:8000
echo   API文档: http://localhost:8000/docs
echo.

echo 正在启动前端服务...
cd /d "%FRONTEND_DIR%"
node --version >nul 2>&1
if not errorlevel 1 (
    if not exist "node_modules" (
        echo 安装前端依赖...
        call npm install
    )
    start "前端服务 - http://localhost:3000" cmd /k "npm run dev"
    echo 前端服务已启动: http://localhost:3000
) else (
    echo 跳过前端启动（未找到 Node.js）
)
cd /d "%PROJECT_DIR%"
echo.

echo ====================================
echo    启动完成！
echo ====================================
echo.
echo 默认账号:
echo   管理员: admin / admin123
echo   学生: student1~student5 / student123
echo.
echo 提示:
echo   - 请保持服务窗口运行
echo   - 浏览器会自动打开页面（如果配置了）
echo   - UniApp 移动端需要使用 HBuilderX 打开 mobile 目录运行
echo.
pause
