@echo off
echo ========================================
echo      研究生后台管理系统 - 一键启动
echo ========================================
echo.

echo [1/2] 启动后端服务...
start "后端服务" cmd /k "cd backend && if not exist venv (python -m venv venv) && call venv\Scripts\activate && pip install -r requirements.txt && python init_data.py && uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo.
timeout /t 5 /nobreak

echo [2/2] 启动前端服务...
start "前端服务" cmd /k "cd frontend && if not exist node_modules (npm install) && npm run serve"

echo.
echo ========================================
echo 启动完成！
echo 后端地址: http://localhost:8000
echo 前端地址: http://localhost:8080
echo API 文档: http://localhost:8000/docs
echo.
echo 默认账号: admin / admin123
echo ========================================
echo.
pause
