@echo off
echo ========================================
echo     研究生管理系统 - 启动说明
echo ========================================
echo.

echo [1] 启动后端服务
echo     cd backend
echo     pip install -r requirements.txt
echo     python init_test_data.py  (首次运行执行)
echo     uvicorn main:app --reload --host 0.0.0.0 --port 8000
echo.

echo [2] 启动前端服务
echo     cd frontend
echo     npm install
echo     npm run serve
echo.

echo [3] 访问地址
echo     后端API文档: http://localhost:8000/docs
echo     前端页面:     http://localhost:3000
echo.

echo [4] 测试账号
echo     管理员: admin / admin123
echo     学生:   student1 / student123
echo.
echo ========================================
pause
