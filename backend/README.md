# 后端启动说明

## 🚀 推荐启动方式（独立版）

```bash
# 无需安装任何依赖
python standalone_server.py
```

## 🧪 测试模式

- 使用模拟LLM数据
- 无需配置API密钥
- 适合开发和测试

## 🔧 真实LLM模式

如果要使用真实的LLM服务：

1. 确保API密钥正确配置
2. 安装依赖: `pip install fastapi uvicorn openai`
3. 运行: `python http_server.py`

## 📍 API端点

- `GET /` - 服务信息
- `GET /health` - 健康检查
- `GET /api/demo` - 演示题目
- `POST /api/generate-questions` - 生成题目