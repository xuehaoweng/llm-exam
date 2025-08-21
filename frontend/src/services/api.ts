import axios from 'axios'
import { QuestionRequest, QuestionResponse } from '@/types'
import { ElMessage } from 'element-plus'

// 创建axios实例
const api = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    console.error('API Error:', error)
    
    if (error.response) {
      const message = error.response.data?.detail || '请求失败'
      ElMessage.error(message)
    } else if (error.request) {
      ElMessage.error('网络连接失败，请检查后端服务是否启动')
    } else {
      ElMessage.error('请求错误')
    }
    
    return Promise.reject(error)
  }
)

// API接口
export const questionApi = {
  // 生成题目
  generateQuestions: (params: QuestionRequest): Promise<QuestionResponse> => {
    return api.post('/api/generate-questions', params)
  },

  // 健康检查
  healthCheck: (): Promise<{ status: string }> => {
    return api.get('/health')
  }
}

export default api