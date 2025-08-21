@echo off
echo 🚀 启动真实LLM版本的AI在线出题系统

echo 📦 安装依赖...
cd backend
pip install requests --quiet

echo 🤖 启动真实LLM后端服务...
start /B python real_llm_server.py

echo ⏰ 等待后端启动...
timeout /t 3

echo 🎨 启动前端...
cd ..\frontend
if not exist "node_modules" (
    echo 安装前端依赖...
    npm install
)

npm run dev

echo ✅ 系统启动完成！
echo 🌐 前端地址: http://localhost:5173
echo 🤖 后端地址: http://localhost:8000 （真实LLM）

pause