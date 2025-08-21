@echo off
echo 🚀 启动AI在线出题系统 - 生产版本

echo 📦 安装后端依赖...
cd backend
pip install -r requirements.txt --quiet

echo 🤖 启动真实LLM后端服务...
start /B python real_llm_server.py

echo ⏰ 等待后端启动...
timeout /t 3

echo 🎨 构建并启动前端...
cd ..\frontend

if not exist "node_modules" (
    echo 安装前端依赖...
    npm install --silent
)

echo 🔨 构建生产版本...
npm run build

echo 🌐 启动前端预览...
npm run preview

echo ✅ 生产环境启动完成！
echo 🌐 前端地址: http://localhost:4173
echo 🤖 后端地址: http://localhost:8000

pause