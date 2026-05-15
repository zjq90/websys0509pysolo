@echo off
echo ========================================
echo 研究生学籍管理系统 - 快速启动脚本
echo ========================================
echo.

echo [1/3] 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装后端依赖...
cd backend
pip install -r requirements.txt

echo.
echo [3/3] 初始化数据库并启动后端服务...
python init_data.py

echo.
echo ========================================
echo 后端服务即将启动...
echo 服务地址: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo ========================================
echo.
echo 启动PC前端请打开新终端，执行:
echo   cd frontend
echo   npm install
echo   npm run dev
echo.
echo 测试账号:
echo   管理员: admin / admin123
echo   学生: 2024001 / 123456
echo.

python main.py

pause
