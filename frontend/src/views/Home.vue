<template>
  <div class="home">
    <header class="topbar">
      <div class="topbar-inner">
        <h1>线上活动报名系统</h1>
        <div class="topbar-right">
          <template v-if="authStore.isLoggedIn">
            <span class="user-name">{{ authStore.user?.name }}</span>
            <el-button text @click="$router.push('/my-enrollments')">我的报名</el-button>
            <el-button v-if="authStore.isAdmin" text type="warning" @click="$router.push('/admin')">后台管理</el-button>
            <el-button text type="danger" @click="handleLogout">退出</el-button>
          </template>
          <template v-else>
            <el-button text @click="$router.push('/login')">登录</el-button>
            <el-button type="primary" size="small" @click="$router.push('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </header>
    <main class="main-content">
      <div class="page-header">
        <h2>活动列表</h2>
        <p class="desc">浏览所有公开活动，选择感兴趣的活动报名参加</p>
      </div>
      <div class="activity-grid" v-loading="loading">
        <el-empty v-if="!loading && activities.length === 0" description="暂无活动" />
        <div v-for="item in activities" :key="item.id" class="activity-card" @click="$router.push(`/activity/${item.id}`)">
          <div class="card-body">
            <h3>{{ item.title }}</h3>
            <p class="card-desc">{{ item.description?.substring(0, 80) || '暂无介绍' }}{{ item.description?.length > 80 ? '...' : '' }}</p>
            <div class="card-meta">
              <span><el-icon><Location /></el-icon> {{ item.location || '待定' }}</span>
              <span><el-icon><Clock /></el-icon> {{ formatTime(item.activity_time) }}</span>
            </div>
          </div>
          <div class="card-footer">
            <span class="count">已报名 {{ item.enrolled_count || 0 }} / {{ item.max_participants }}</span>
            <el-tag size="small" :type="item.enrolled_count >= item.max_participants ? 'danger' : 'success'">
              {{ item.enrolled_count >= item.max_participants ? '已满' : '可报名' }}
            </el-tag>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const router = useRouter()
const authStore = useAuthStore()
const activities = ref([])
const loading = ref(false)

const formatTime = (t) => {
  if (!t) return ''
  const d = new Date(t)
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`
}

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}

onMounted(async () => {
  loading.value = true
  try {
    const res = await api.get('/activities')
    activities.value = res.data
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.home { min-height: 100vh; background: #f5f7fa; }
.topbar { background: #fff; box-shadow: 0 1px 4px rgba(0,0,0,0.08); position: sticky; top: 0; z-index: 100; }
.topbar-inner { max-width: 1200px; margin: 0 auto; padding: 0 24px; height: 56px; display: flex; align-items: center; justify-content: space-between; }
.topbar-inner h1 { font-size: 18px; color: #303133; }
.topbar-right { display: flex; align-items: center; gap: 8px; }
.user-name { font-size: 14px; color: #606266; margin-right: 8px; }
.main-content { max-width: 1200px; margin: 0 auto; padding: 32px 24px; }
.page-header { margin-bottom: 24px; }
.page-header h2 { font-size: 22px; color: #303133; margin-bottom: 4px; }
.page-header .desc { font-size: 14px; color: #909399; }
.activity-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 16px; min-height: 200px; }
.activity-card { background: #fff; border-radius: 8px; border: 1px solid #ebeef5; cursor: pointer; transition: box-shadow 0.2s, transform 0.2s; overflow: hidden; }
.activity-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,0.08); transform: translateY(-2px); }
.card-body { padding: 20px 20px 12px; }
.card-body h3 { font-size: 16px; color: #303133; margin-bottom: 8px; }
.card-desc { font-size: 13px; color: #909399; line-height: 1.6; margin-bottom: 12px; }
.card-meta { display: flex; gap: 16px; font-size: 13px; color: #606266; }
.card-meta span { display: flex; align-items: center; gap: 4px; }
.card-footer { padding: 10px 20px; border-top: 1px solid #f2f3f5; display: flex; justify-content: space-between; align-items: center; }
.card-footer .count { font-size: 13px; color: #909399; }
</style>
