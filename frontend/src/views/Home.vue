<template>
  <div class="home-container">
    <!-- 头部 -->
    <header class="header">
      <div class="header-content">
        <h1 class="title">AI在线出题工具</h1>
        <p class="subtitle">输入领域关键词、选择难度和题目数量，AI将为您生成高质量的选择题</p>
      </div>
    </header>

    <div class="main-content">
      <!-- 题目生成表单 -->
      <el-card class="form-card" shadow="hover">
        <el-form 
          :model="form" 
          :rules="rules" 
          ref="formRef" 
          label-position="top"
        >
          <el-row :gutter="20" align="bottom">
            <el-col :span="10">
              <el-form-item label="领域关键词" prop="keyword">
                <el-input
                  v-model="form.keyword"
                  placeholder="例如：机器学习、Python、文艺复兴..."
                  size="large"

                  clearable
                />
              </el-form-item>
            </el-col>
            <el-col :span="5">
              <el-form-item label="难度" prop="difficulty">
                <el-select 
                  v-model="form.difficulty" 
                  placeholder="选择难度"
                  size="large"
                  style="width: 100%"
                >
                  <el-option label="简单" value="简单" />
                  <el-option label="中等" value="中等" />
                  <el-option label="困难" value="困难" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="5">
              <el-form-item label="题目数量" prop="count">
                <el-input-number
                  v-model="form.count"
                  :min="1"
                  :max="20"
                  size="large"
                  style="width: 100%"
                />
              </el-form-item>
            </el-col>
            <el-col :span="4">
              <el-button
                type="primary"
                size="large"
                :loading="questionStore.isGenerating"
                @click="generateQuestions"

                style="width: 100%"
              >
                {{ questionStore.isGenerating ? '生成中...' : '生成题目' }}
              </el-button>
            </el-col>
          </el-row>
        </el-form>
      </el-card>

      <!-- 题目显示区域 -->
      <div v-if="questionStore.questions.length > 0" class="questions-section">
        <!-- 统计信息 -->
        <el-card class="stats-card" shadow="hover">
          <div class="stats-content">
            <div class="stat-item">
              <span class="stat-label">已答题数量</span>
              <span class="stat-value">{{ questionStore.answeredCount }} / {{ questionStore.totalQuestions }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">正确率</span>
              <span class="stat-value">{{ questionStore.correctRate }}%</span>
            </div>
          </div>
        </el-card>

        <!-- 题目导航 -->
        <div class="question-nav">
          <el-button 
            :disabled="questionStore.currentQuestionIndex === 0"
            @click="questionStore.prevQuestion()"

          >
            上一题
          </el-button>
          
          <span class="question-count">
            题目 {{ questionStore.currentQuestionIndex + 1 }} / {{ questionStore.totalQuestions }}
          </span>
          
          <el-button 
            :disabled="questionStore.currentQuestionIndex === questionStore.totalQuestions - 1"
            @click="questionStore.nextQuestion()"
          >
            下一题 →
          </el-button>
        </div>

        <!-- 当前题目 -->
        <QuestionCard 
          v-if="questionStore.currentQuestion"
          :question="questionStore.currentQuestion"
          :questionIndex="questionStore.currentQuestionIndex"
          :userAnswer="questionStore.getUserAnswer(questionStore.currentQuestionIndex)"
          @answer-selected="handleAnswerSelected"
        />
      </div>

      <!-- 空状态 -->
      <el-empty 
        v-else 
        description="请输入关键词并生成题目" 
        :image-size="200"
      />
    </div>

    <!-- 页脚 -->
    <footer class="footer">
      <p>© 2023 AI在线出题工具 | 基于大语言模型技术</p>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElMessage, ElForm } from 'element-plus'
// 移除图标导入以避免兼容性问题
import { useQuestionStore } from '@/stores/question'
import { questionApi } from '@/services/api'
import QuestionCard from '@/components/QuestionCard.vue'
import type { QuestionRequest } from '@/types'

const questionStore = useQuestionStore()
const formRef = ref<InstanceType<typeof ElForm>>()

// 表单数据
const form = reactive<QuestionRequest>({
  keyword: '',
  difficulty: '中等',
  count: 5
})

// 表单验证规则
const rules = {
  keyword: [
    { required: true, message: '请输入领域关键词', trigger: 'blur' }
  ]
}

// 生成题目
const generateQuestions = async () => {
  if (!formRef.value) return
  
  try {
    const valid = await formRef.value.validate()
    if (!valid) return
    
    questionStore.isGenerating = true
    const response = await questionApi.generateQuestions(form)
    questionStore.setQuestions(response.questions)
    
    ElMessage.success(`成功生成 ${response.questions.length} 道题目`)
  } catch (error) {
    console.error('生成题目失败:', error)
  } finally {
    questionStore.isGenerating = false
  }
}

// 处理用户答案选择
const handleAnswerSelected = (questionIndex: number, answer: 'A' | 'B' | 'C' | 'D') => {
  questionStore.setUserAnswer(questionIndex, answer)
}
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.header {
  text-align: center;
  padding: 40px 20px;
}

.header-content {
  max-width: 800px;
  margin: 0 auto;
}

.title {
  font-size: 2.5rem;
  color: #3a0ca3;
  margin-bottom: 10px;
  font-weight: bold;
}

.subtitle {
  font-size: 1.1rem;
  color: #666;
  line-height: 1.6;
}

.main-content {
  flex: 1;
  max-width: 1000px;
  margin: 0 auto;
  width: 100%;
  padding: 0 20px;
}

.form-card {
  margin-bottom: 30px;
}

.questions-section {
  margin-top: 30px;
}

.stats-card {
  margin-bottom: 20px;
}

.stats-content {
  display: flex;
  justify-content: space-around;
  align-items: center;
}

.stat-item {
  text-align: center;
}

.stat-label {
  display: block;
  font-size: 14px;
  color: #666;
  margin-bottom: 4px;
}

.stat-value {
  display: block;
  font-size: 20px;
  font-weight: bold;
  color: #3a0ca3;
}

.question-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.question-count {
  font-weight: 600;
  color: #3a0ca3;
  font-size: 16px;
}

.footer {
  text-align: center;
  padding: 40px 20px;
  color: #6c757d;
  font-size: 0.9rem;
  margin-top: 40px;
}

@media (max-width: 768px) {
  .title {
    font-size: 2rem;
  }
  
  .question-nav {
    flex-direction: column;
    gap: 15px;
  }
  
  .stats-content {
    flex-direction: column;
    gap: 20px;
  }
}
</style>