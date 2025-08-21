# AI在线出题系统 - 后端Docker配置（真实LLM版本）
FROM python:3.11-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY real_llm_server.py .
COPY llm_compatible.py .

# 复制项目根目录的llm.py（如果需要配置参考）
COPY ../llm.py ./llm_original.py

EXPOSE 8000

# 启动真实LLM服务器
CMD ["python", "real_llm_server.py"]