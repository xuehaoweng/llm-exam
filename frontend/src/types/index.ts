// 题目选项接口
export interface QuestionOption {
  A: string
  B: string
  C: string
  D: string
}

// 题目接口
export interface Question {
  question: string
  A: string
  B: string
  C: string
  D: string
  answer: 'A' | 'B' | 'C' | 'D'
  answer_explain: string
}

// 生成题目请求接口
export interface QuestionRequest {
  keyword: string
  difficulty: '简单' | '中等' | '困难'
  count: number
}

// 生成题目响应接口
export interface QuestionResponse {
  questions: Question[]
}

// 用户答案接口
export interface UserAnswer {
  questionIndex: number
  answer: 'A' | 'B' | 'C' | 'D' | null
  isCorrect: boolean
}