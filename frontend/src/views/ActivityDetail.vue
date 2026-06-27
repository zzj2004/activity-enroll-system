<template>
  <div class="detail-page">
    <header class="topbar">
      <div class="topbar-inner">
        <el-button text @click="$router.back()"><el-icon><ArrowLeft /></el-icon> 返回</el-button>
        <h1>活动详情</h1>
        <div></div>
      </div>
    </header>
    <main class="main-content" v-loading="loading">
      <el-card v-if="activity" shadow="never">
        <template #header>
          <div class="card-header">
            <h2>{{ activity.title }}</h2>
            <el-tag :type="activity.enrolled_count >= activity.max_participants ? 'danger' : 'success'">
              {{ activity.enrolled_count >= activity.max_participants ? '名额已满' : '可报名' }}
            </el-tag>
          </div>
        </template>
        <div class="detail-body">
          <div class="info-row"><span class="label">活动时间：</span><span>{{ formatTime(activity.activity_time) }}</span></div>
          <div class="info-row"><span class="label">活动地点：</span><span>{{ activity.location || '待定' }}</span></div>
          <div class="info-row"><span class="label">名额限制：</span><span>{{ activity.max_participants }} 人</span></div>
          <div class="info-row"><span class="label">已报名：</span><span>{{ activity.enrolled_count || 0 }} 人</span></div>
          <div class="desc-section">
            <h3>活动介绍</h3>
            <p>{{ activity.description || '暂无详细介绍' }}</p>
          </div>
          <div class="action-row">
            <el-button
              type="primary"
              size="large"
              :disabled="activity.enrolled_count >= activity.max_participants || !authStore.isLoggedIn"
              :loading="enrolling"
              @click="handleEnroll"
            >
              {{ authStore.isLoggedIn ? '立即报名' : '请先登录后再报名' }}
            </el-button>
            <el-button v-if="!authStore.isLoggedIn" size="large" @click="$router.push('/login')">去登录</el-button>
          </div>
        </div>
      </el-card>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import api from '../api'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()
const activity = ref(null)
const loading = ref(false)
const enrolling = ref(false)

const formatTime = (t) => {
  if (!t) return ''
  const d = new Date(t)
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`
}

const handleEnroll = async () => { // 提交报名请求并跳转到我的报名页
  enrolling.value = true
  try {
    await api.post('/enrollments', { activity_id: activity.value.id })
    ElMessage.success('报名成功，等待管理员审核')
    router.push('/my-enrollments')
  } catch (e) {
    // 错误已由全局拦截器统一处理，这里不再重复提示
  } finally {
    enrolling.value = false
  }
}

onMounted(async () => { // 页面加载时查询活动详情
  loading.value = true
  try {
    const res = await api.get(`/activities/${route.params.id}`)
    activity.value = res.data
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.detail-page { min-height: 100vh; background: #f5f7fa; }
.topbar { background: #fff; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
.topbar-inner { max-width: 900px; margin: 0 auto; padding: 0 24px; height: 56px; display: flex; align-items: center; justify-content: space-between; }
.topbar-inner h1 { font-size: 18px; color: #303133; }
.main-content { max-width: 900px; margin: 24px auto; padding: 0 24px; }
.card-header { display: flex; justify-content: space-between; align-items: center; }
.card-header h2 { font-size: 20px; }
.detail-body { padding: 8px 0; }
.info-row { padding: 10px 0; font-size: 15px; color: #303133; display: flex; }
.info-row .label { color: #909399; width: 90px; flex-shrink: 0; }
.desc-section { margin-top: 24px; padding-top: 20px; border-top: 1px solid #ebeef5; }
.desc-section h3 { font-size: 16px; margin-bottom: 12px; color: #303133; }
.desc-section p { font-size: 14px; color: #606266; line-height: 1.8; white-space: pre-wrap; }
.action-row { margin-top: 32px; display: flex; gap: 12px; }
</style>
