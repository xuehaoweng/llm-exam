import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Question, UserAnswer } from '@/types'

export const useQuestionStore = defineStore('question', () => {
  // 状态
  const questions = ref<Question[]>([])
  const userAnswers = ref<UserAnswer[]>([])
  const currentQuestionIndex = ref(0)
  const isGenerating = ref(false)

  // 计算属性
  const currentQuestion = computed(() => {
    if (questions.value.length === 0) return null
    return questions.value[currentQuestionIndex.value]
  })

  const totalQuestions = computed(() => questions.value.length)

  const answeredCount = computed(() => {
    return userAnswers.value.filter(answer => answer.answer !== null).length
  })

  const correctCount = computed(() => {
    return userAnswers.value.filter(answer => answer.isCorrect).length
  })

  const correctRate = computed(() => {
    if (answeredCount.value === 0) return 0
    return Math.round((correctCount.value / answeredCount.value) * 100)
  })

  // 方法
  const setQuestions = (newQuestions: Question[]) => {
    questions.value = newQuestions
    userAnswers.value = newQuestions.map((_, index) => ({
      questionIndex: index,
      answer: null,
      isCorrect: false
    }))
    currentQuestionIndex.value = 0
  }

  const setUserAnswer = (questionIndex: number, answer: 'A' | 'B' | 'C' | 'D') => {
    const userAnswer = userAnswers.value.find(ua => ua.questionIndex === questionIndex)
    if (userAnswer) {
      userAnswer.answer = answer
      userAnswer.isCorrect = questions.value[questionIndex].answer === answer
    }
  }

  const getUserAnswer = (questionIndex: number) => {
    return userAnswers.value.find(ua => ua.questionIndex === questionIndex)?.answer || null
  }

  const nextQuestion = () => {
    if (currentQuestionIndex.value < questions.value.length - 1) {
      currentQuestionIndex.value++
    }
  }

  const prevQuestion = () => {
    if (currentQuestionIndex.value > 0) {
      currentQuestionIndex.value--
    }
  }

  const goToQuestion = (index: number) => {
    if (index >= 0 && index < questions.value.length) {
      currentQuestionIndex.value = index
    }
  }

  const resetQuestions = () => {
    questions.value = []
    userAnswers.value = []
    currentQuestionIndex.value = 0
  }

  return {
    // 状态
    questions,
    userAnswers,
    currentQuestionIndex,
    isGenerating,
    
    // 计算属性
    currentQuestion,
    totalQuestions,
    answeredCount,
    correctCount,
    correctRate,
    
    // 方法
    setQuestions,
    setUserAnswer,
    getUserAnswer,
    nextQuestion,
    prevQuestion,
    goToQuestion,
    resetQuestions
  }
})