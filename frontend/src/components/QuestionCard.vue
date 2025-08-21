<template>
  <el-card class="question-card" shadow="hover">
    <div class="question-content">
      <!-- 题目文本 -->
      <h3 class="question-text">{{ question.question }}</h3>
      
      <!-- 选项 -->
      <div class="options-container">
        <div 
          v-for="option in optionKeys" 
          :key="option"
          class="option-item"
          :class="{
            'option-selected': userAnswer === option,
            'option-correct': showResult && question.answer === option,
            'option-incorrect': showResult && userAnswer === option && question.answer !== option
          }"
          @click="selectOption(option)"
        >
          <div class="option-prefix">{{ option }}</div>
          <div class="option-content">{{ question[option] }}</div>
        </div>
      </div>

      <!-- 答案解析 -->
      <div v-if="showResult" class="answer-section">
        <el-divider content-position="left">
          <el-icon><InfoFilled /></el-icon>
          答案与解析
        </el-divider>
        
        <div class="answer-content">
          <p class="correct-answer">
            <strong>正确答案：</strong>
            <el-tag type="success" size="large">{{ question.answer }}</el-tag>
          </p>
          <div class="explanation">
            <p><strong>详细解析：</strong></p>
            <p>{{ question.answer_explain }}</p>
          </div>
        </div>
      </div>
      
      <!-- 显示/隐藏解析按钮 -->
      <div class="action-buttons">
        <el-button 
          v-if="userAnswer"
          @click="toggleResult"
          :type="showResult ? 'default' : 'primary'"
        >
          {{ showResult ? '隐藏解析' : '查看解析' }}
        </el-button>
      </div>
    </div>
  </el-card>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { InfoFilled } from '@element-plus/icons-vue'
import type { Question } from '@/types'

interface Props {
  question: Question
  questionIndex: number
  userAnswer: 'A' | 'B' | 'C' | 'D' | null
}

interface Emits {
  (e: 'answer-selected', questionIndex: number, answer: 'A' | 'B' | 'C' | 'D'): void
}

const props = defineProps<Props>()
const emit = defineEmits<Emits>()

const showResult = ref(false)

const optionKeys = ['A', 'B', 'C', 'D'] as const

// 选择选项
const selectOption = (option: 'A' | 'B' | 'C' | 'D') => {
  emit('answer-selected', props.questionIndex, option)
}

// 切换显示结果
const toggleResult = () => {
  showResult.value = !showResult.value
}

// 当用户选择答案后，自动显示是否正确的提示
const isAnswerCorrect = computed(() => {
  if (!props.userAnswer) return null
  return props.question.answer === props.userAnswer
})
</script>

<style scoped>
.question-card {
  margin-bottom: 20px;
}

.question-content {
  padding: 10px;
}

.question-text {
  font-size: 18px;
  line-height: 1.6;
  margin-bottom: 25px;
  color: #2c3e50;
  font-weight: 500;
}

.options-container {
  margin-bottom: 20px;
}

.option-item {
  display: flex;
  align-items: flex-start;
  padding: 15px;
  margin-bottom: 12px;
  background: #f8f9fa;
  border: 2px solid #e9ecef;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.option-item:hover {
  background: #e9ecef;
  border-color: #4361ee;
}

.option-item.option-selected {
  background: #d8e2ff;
  border-color: #4361ee;
}

.option-item.option-correct {
  background: #d4edda;
  border-color: #28a745;
}

.option-item.option-incorrect {
  background: #f8d7da;
  border-color: #dc3545;
}

.option-prefix {
  min-width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fff;
  border-radius: 50%;
  font-weight: bold;
  color: #4361ee;
  margin-right: 15px;
  flex-shrink: 0;
}

.option-correct .option-prefix {
  background: #28a745;
  color: white;
}

.option-incorrect .option-prefix {
  background: #dc3545;
  color: white;
}

.option-content {
  flex: 1;
  line-height: 1.5;
  font-size: 15px;
}

.answer-section {
  margin-top: 25px;
  padding-top: 20px;
}

.answer-content {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  border-left: 4px solid #4361ee;
}

.correct-answer {
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.explanation {
  line-height: 1.6;
}

.explanation p {
  margin-bottom: 8px;
}

.action-buttons {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}

@media (max-width: 768px) {
  .question-text {
    font-size: 16px;
  }
  
  .option-content {
    font-size: 14px;
  }
}
</style>