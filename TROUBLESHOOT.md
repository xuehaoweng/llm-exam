# 🔧 故障排除指南

## Python 3.13 兼容性问题

### 问题描述
Python 3.13 与某些旧版本的 FastAPI/Pydantic 存在兼容性问题，主要表现为：
- `pydantic-core` 编译失败
- `ForwardRef._evaluate()` 参数错误

### 解决方案

#### 方案1：使用简化版后端（推荐）

我已经创建了一个简化版本，避免复杂依赖：

```bash
cd backend

# 安装简化依赖
pip install fastapi uvicorn openai

# 运行简化版后端
python simple_main.py
```

#### 方案2：使用预编译包

```bash
cd backend
pip install --only-binary=:all: -r requirements.txt
```

#### 方案3：降级Python版本

如果可能，建议使用 Python 3.10 或 3.11：

```bash
# 使用 Python 3.11
python3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

#### 方案4：使用 conda 环境

```bash
# 创建 conda 环境
conda create -n ai-exam python=3.11
conda activate ai-exam
pip install -r requirements.txt
```

### 快速启动脚本

我已经创建了几个启动脚本：

- `run-simple-backend.bat` - Windows 简化版启动脚本
- `install-backend.bat` - Windows 完整版安装脚本
- `start-dev.sh` - Linux/macOS 开发环境启动脚本

### 依赖版本对照表

| Python 版本 | FastAPI 版本 | Pydantic 版本 | 状态 |
|-------------|-------------|---------------|------|
| 3.13        | 0.104.1+    | 2.5.0+       | ⚠️ 需要编译 |
| 3.11-3.12   | 0.100.0+    | 2.0.0+       | ✅ 推荐 |
| 3.9-3.10    | 0.95.0+     | 1.10.0+      | ✅ 稳定 |

### 测试后端是否正常

运行后端后，访问以下地址测试：

- 健康检查: http://localhost:8000/health
- API 文档: http://localhost:8000/docs
- 根路径: http://localhost:8000

### 常见错误及解决方法

#### 1. 编译错误
```
error: package `regex-syntax v0.8.2` cannot be built
```
**解决**: 使用简化版后端或预编译包

#### 2. ForwardRef 错误
```
TypeError: ForwardRef._evaluate() missing 1 required keyword-only argument
```
**解决**: 升级到最新版本或使用简化版后端

#### 3. 模块导入错误
```
ModuleNotFoundError: No module named 'llm'
```
**解决**: 确保在项目根目录运行，或检查 `llm.py` 文件存在

### 手动测试 API

后端启动成功后，可以手动测试：

```bash
# 测试健康检查
curl http://localhost:8000/health

# 测试生成题目
curl -X POST "http://localhost:8000/api/generate-questions" \
     -H "Content-Type: application/json" \
     -d '{"keyword": "Python", "difficulty": "中等", "count": 3}'
```

### 联系支持

如果以上方案都无法解决问题，请提供：
1. Python 版本 (`python --version`)
2. 操作系统信息
3. 完整的错误日志
4. 已尝试的解决方案