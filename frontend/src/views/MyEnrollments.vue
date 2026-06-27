<template>
  <div class="my-page">
    <header class="topbar">
      <div class="topbar-inner">
        <el-button text @click="$router.push('/')"><el-icon><ArrowLeft /></el-icon> 首页</el-button>
        <h1>我的报名</h1>
        <div></div>
      </div>
    </header>
    <main class="main-content" v-loading="loading">
      <el-empty v-if="!loading && enrollments.length === 0" description="暂无报名记录" />
      <el-table v-else :data="enrollments" style="width:100%" stripe>
        <el-table-column prop="activity_title" label="活动名称" min-width="180" />
        <el-table-column label="报名时间" width="180">
          <template #default="{ row }">{{ formatTime(row.enrolled_at) }}</template>
        </el-table-column>
        <el-table-column label="审核状态" width="120">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="review_comment" label="审核备注" min-width="140" />
        <el-table-column label="操作" width="100">
          <template #default="{ row }">
            <el-button
              v-if="row.status === 'pending'"
              type="danger"
              size="small"
              text
              @click="handleCancel(row)"
            >取消报名</el-button>
          </template>
        </el-table-column>
      </el-table>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../api'

const enrollments = ref([])
const loading = ref(false)

const formatTime = (t) => {
  if (!t) return ''
  const d = new Date(t)
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`
}

const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger', cancelled: 'info' }[s] || 'info')
const statusLabel = (s) => ({ pending: '待审核', approved: '已通过', rejected: '已驳回', cancelled: '已取消' }[s] || s)

const handleCancel = async (row) => {
  try {
    await ElMessageBox.confirm('确定取消该报名？', '确认', { type: 'warning' })
  } catch { return }
  await api.post(`/enrollments/${row.id}/cancel`)
  ElMessage.success('已取消报名')
  row.status = 'cancelled'
}

onMounted(async () => {
  loading.value = true
  try {
    const res = await api.get('/enrollments/my')
    enrollments.value = res.data
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.my-page { min-height: 100vh; background: #f5f7fa; }
.topbar { background: #fff; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
.topbar-inner { max-width: 1000px; margin: 0 auto; padding: 0 24px; height: 56px; display: flex; align-items: center; justify-content: space-between; }
.topbar-inner h1 { font-size: 18px; color: #303133; }
.main-content { max-width: 1000px; margin: 24px auto; padding: 0 24px; }
</style>
