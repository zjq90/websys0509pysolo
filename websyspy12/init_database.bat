@echo off
echo ========================================
echo 博士后招录管理系统 - 数据库初始化
echo ========================================
echo.

cd backend

echo [1/2] 删除旧数据库...
if exist "postdoctoral.db" (
    del "postdoctoral.db"
    echo 已删除旧数据库
) else (
    echo 无旧数据库
)

echo.
echo [2/2] 生成测试数据...
py app/seed.py

echo.
echo ========================================
echo 数据库初始化完成！
echo ========================================
echo.
echo 默认账号:
echo   管理员: admin / admin123
echo   导师:   advisor1 / advisor123
echo   学生:   student1 / student123
echo.
pause
