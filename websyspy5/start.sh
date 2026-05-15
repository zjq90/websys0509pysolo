
#!/bin/bash
echo "========================================"
echo "    研究生学位管理系统 - 启动脚本"
echo "========================================"
echo ""

echo "[1/4] 检查Python环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python，请先安装Python 3.8+"
    exit 1
fi
echo "Python环境检查通过"
echo ""

echo "[2/4] 检查Node.js环境..."
if ! command -v node &> /dev/null; then
    echo "警告: 未找到Node.js，将无法启动前端"
    NODE_FOUND=0
else
    echo "Node.js环境检查通过"
    NODE_FOUND=1
fi
echo ""

echo "[3/4] 启动后端服务..."
cd backend
if [ ! -d "venv" ]; then
    echo "正在创建Python虚拟环境..."
    python3 -m venv venv
fi

echo "激活虚拟环境并安装依赖..."
source venv/bin/activate
pip install -r requirements.txt > /dev/null 2>&1

echo "初始化数据库和测试数据..."
python3 init_data.py

echo ""
echo "启动后端API服务 (http://localhost:8000)..."
echo "API文档: http://localhost:8000/docs"
echo ""

gnome-terminal -- bash -c "cd backend && source venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000" 2>/dev/null || \
xterm -e "cd backend && source venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000" 2>/dev/null || \
echo "后端服务将在当前终端启动" && uvicorn main:app --reload --host 0.0.0.0 --port 8000 &

if [ $NODE_FOUND -eq 1 ]; then
    echo ""
    echo "[4/4] 启动前端服务..."
    cd ../frontend
    if [ ! -d "node_modules" ]; then
        echo "正在安装前端依赖..."
        npm install
    fi
    
    echo "启动前端服务 (http://localhost:3000)..."
    gnome-terminal -- bash -c "cd frontend && npm run serve" 2>/dev/null || \
    xterm -e "cd frontend && npm run serve" 2>/dev/null || \
    npm run serve &
fi

echo ""
echo "========================================"
echo "系统启动中，请稍候..."
echo "========================================"
echo ""
echo "后端地址: http://localhost:8000"
echo "API文档: http://localhost:8000/docs"
if [ $NODE_FOUND -eq 1 ]; then
    echo "前端地址: http://localhost:3000"
fi
echo ""
echo "默认账号:"
echo "  管理员: admin / admin123"
echo "  学生: zhangsan / 123456"
echo ""
