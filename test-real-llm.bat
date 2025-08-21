@echo off
echo 🧪 测试真实LLM连接

cd backend

echo 📦 安装兼容依赖...
pip install requests --quiet

echo 🤖 测试LLM调用...
python llm_compatible.py

if %errorlevel% equ 0 (
    echo ✅ LLM测试成功！
    echo 🚀 启动真实LLM服务器...
    python real_llm_server.py
) else (
    echo ❌ LLM测试失败，请检查API密钥和网络连接
    pause
)

pause