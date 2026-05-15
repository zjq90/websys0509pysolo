@echo off
echo ====================================
echo 研究生培养管理系统启动脚本
echo ====================================
echo.

echo 正在获取本机IP地址...
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do (
    for /f "tokens=1 delims= " %%i in ("%%a") do set LOCAL_IP=%%i
)

echo 本机IP地址: %LOCAL_IP%
echo.

echo [1/3] 启动后端服务...
cd backend
start "后端服务" cmd /k "uvicorn main:app --reload --host 0.0.0.0 --port 8000"
cd ..

timeout /t 3 /nobreak >nul

echo [2/3] 启动前端服务...
cd frontend
start "前端服务" cmd /k "npm run dev"
cd ..

echo [3/3] 启动手机端(H5)...
cd mobile
start "手机端服务" cmd /k "npm run dev:h5"
cd ..

echo.
echo ====================================
echo 服务启动中...
echo 后端API: http://%LOCAL_IP%:8000
echo API文档: http://%LOCAL_IP%:8000/docs
echo 前端页面: http://%LOCAL_IP%:3000
echo 手机端(H5): http://%LOCAL_IP%:3001
echo.
echo 重要提示:
echo   - 手机APP端请将后端IP修改为: %LOCAL_IP%
echo   - 修改文件: mobile/src/utils/request.js
echo   - APP端测试建议用 Android 模拟器: 10.0.2.2
echo   - 真机测试请确保手机和电脑在同一局域网
echo ====================================
echo.
echo 如需初始化数据库，请在后端目录运行: python init_data.py
echo 测试账号: admin / 123456
pause
