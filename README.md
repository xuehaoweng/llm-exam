# AI在线出题系统

基于Vue3+TypeScript+ElementPlus前端和FastAPI后端的AI在线出题系统，通过大语言模型自动生成选择题。

## 项目特性

- 🤖 **AI驱动**: 基于大语言模型生成高质量题目
- 🎨 **现代界面**: Vue3 + TypeScript + ElementPlus 构建的响应式UI
- ⚡ **高性能**: FastAPI后端提供快速API响应
- 📱 **响应式设计**: 支持桌面和移动端访问
- 🎯 **智能评估**: 实时答题统计和正确率计算
- 🔧 **易于部署**: Docker容器化支持

## 技术栈

### 前端
- Vue 3.3+ (Composition API)
- TypeScript 5.3+
- Element Plus 2.4+
- Pinia (状态管理)
- Vue Router 4
- Axios (HTTP客户端)
- Vite (构建工具)

### 后端  
- Python 标准库 (HTTP服务器)
- Requests (HTTP客户端)
- 兼容的LLM API调用

## 项目结构

```
ai-demo-exam/
├── backend/                 # 后端代码
│   ├── real_llm_server.py  # 真实LLM服务器主文件
│   ├── llm_compatible.py   # 兼容的LLM调用模块
│   ├── requirements.txt    # Python依赖
│   └── Dockerfile         # 后端Docker配置
├── frontend/               # 前端代码
│   ├── src/               # 源代码
│   │   ├── components/    # Vue组件
│   │   ├── views/         # 页面视图
│   │   ├── stores/        # Pinia状态管理
│   │   ├── services/      # API服务
│   │   ├── types/         # TypeScript类型定义
│   │   └── router/        # 路由配置
│   ├── public/            # 静态资源
│   ├── package.json       # 前端依赖
│   └── Dockerfile        # 前端Docker配置
├── llm.py                 # 大模型调用逻辑
├── demo.html             # 原始HTML演示页面
├── app.py                # 原始Dash应用
├── docker-compose.yml    # Docker编排配置
├── start-dev.sh          # 开发环境启动脚本
└── README.md             # 项目说明文档
```

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 18+
- npm 或 yarn

### 1. 克隆项目

```bash
git clone <repository-url>
cd ai-demo-exam
```

### 2. 配置大模型API密钥

编辑 `llm.py` 文件，设置您的API密钥：

```python
# 请更换成你的deepseek服务密钥
api_key = "sk-your-api-key-here"
```

### 3. 使用启动脚本（推荐）

```bash
# Windows - 真实LLM版本
start-real-llm.bat

# Windows - 生产版本
start-production.bat
```

### 4. 手动启动

#### 启动后端

```bash
cd backend
pip install -r requirements.txt
python real_llm_server.py
```

#### 启动前端

```bash
cd frontend
npm install
npm run dev
```

### 5. 访问应用

- 前端应用: http://localhost:5173
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## Docker部署

### 使用Docker Compose

```bash
# 构建并启动服务
docker-compose up --build

# 后台运行
docker-compose up -d
```

### 单独构建

```bash
# 构建后端
cd backend
docker build -t ai-question-backend .

# 构建前端
cd frontend
docker build -t ai-question-frontend .
```

## API接口

### 生成题目

**POST** `/api/generate-questions`

请求体：
```json
{
  "keyword": "Python编程",
  "difficulty": "中等",
  "count": 5
}
```

响应：
```json
{
  "questions": [
    {
      "question": "题目内容",
      "A": "选项A",
      "B": "选项B", 
      "C": "选项C",
      "D": "选项D",
      "answer": "A",
      "answer_explain": "答案解析"
    }
  ]
}
```

### 健康检查

**GET** `/health`

响应：
```json
{
  "status": "healthy"
}
```

## 使用说明

1. **输入关键词**: 在领域关键词输入框中输入您想要出题的领域，如"Python编程"、"机器学习"等
2. **选择难度**: 从下拉菜单中选择题目难度（简单、中等、困难）
3. **设置数量**: 选择要生成的题目数量（1-20题）
4. **生成题目**: 点击"生成题目"按钮，AI将自动生成题目
5. **答题练习**: 逐题作答，系统会实时统计答题进度和正确率
6. **查看解析**: 选择答案后可查看详细的答案解析

## 开发说明

### 前端开发

```bash
cd frontend

# 安装依赖
npm install

# 开发模式
npm run dev

# 构建生产版本
npm run build

# 预览生产构建
npm run preview
```

### 后端开发

```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 开发模式（自动重载）
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
python main.py
```

### 代码规范

- 前端使用 TypeScript 严格模式
- 后端使用 FastAPI 和 Pydantic 进行数据验证
- 所有接口都有完整的类型定义
- 遵循 Vue 3 Composition API 最佳实践

## 故障排除

### 常见问题

1. **无法生成题目**
   - 检查 `llm.py` 中的API密钥是否正确
   - 确认网络连接正常
   - 查看后端控制台错误信息

2. **前端无法连接后端**  
   - 确认后端服务已启动（http://localhost:8000）
   - 检查防火墙设置
   - 查看浏览器控制台网络错误

3. **LLM API调用失败**
   - 检查API密钥有效性
   - 确认账户余额充足
   - 查看网络连接状态

### 日志查看

```bash
# 查看后端日志
cd backend && python real_llm_server.py

# 查看前端开发服务器日志
cd frontend && npm run dev

# 测试LLM连接
cd backend && python llm_compatible.py
```

## 贡献指南

1. Fork 项目
2. 创建特性分支: `git checkout -b feature/your-feature`
3. 提交更改: `git commit -am 'Add some feature'`
4. 推送分支: `git push origin feature/your-feature`
5. 提交Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 支持

如果您遇到问题或有建议，请：
- 提交 [Issue](https://github.com/your-repo/issues)
- 发送邮件到: your-email@example.com

---

© 2023 AI在线出题工具 | 基于大语言模型技术