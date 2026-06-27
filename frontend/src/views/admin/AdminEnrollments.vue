<template>
  <div class="admin-enrollments" v-loading="loading">
    <div class="page-toolbar">
      <h2>报名审核</h2>
      <div class="filters">
        <el-select v-model="filterActivity" placeholder="选择活动" clearable @change="fetchData" style="width:200px">
          <el-option v-for="a in activities" :key="a.id" :label="a.title" :value="a.id" />
        </el-select>
        <el-select v-model="filterStatus" placeholder="审核状态" clearable @change="fetchData" style="width:120px">
          <el-option label="待审核" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="已驳回" value="rejected" />
          <el-option label="已取消" value="cancelled" />
        </el-select>
      </div>
    </div>
    <el-table :data="enrollments" stripe>
      <el-table-column prop="user_name" label="报名用户" width="100" />
      <el-table-column prop="activity_title" label="活动名称" min-width="150" />
      <el-table-column label="报名时间" width="170">
        <template #default="{ row }">{{ formatTime(row.enrolled_at) }}</template>
      </el-table-column>
      <el-table-column label="状态" width="90">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ statusLabel(row.status) }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="review_comment" label="审核备注" min-width="120" />
      <el-table-column label="操作" width="180" v-if="filterStatus === 'pending' || !filterStatus">
        <template #default="{ row }">
          <template v-if="row.status === 'pending'">
            <el-button size="small" type="success" @click="review(row, 'approved')">通过</el-button>
            <el-button size="small" type="danger" @click="review(row, 'rejected')">驳回</el-button>
          </template>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../../api'

const activities = ref([])
const enrollments = ref([])
const loading = ref(false)
const filterActivity = ref(null)
const filterStatus = ref('pending')

const formatTime = (t) => {
  if (!t) return ''
  const d = new Date(t)
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`
}

const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger', cancelled: 'info' }[s] || 'info')
const statusLabel = (s) => ({ pending: '待审核', approved: '已通过', rejected: '已驳回', cancelled: '已取消' }[s] || s)

const review = async (row, status) => {
  const label = status === 'approved' ? '通过' : '驳回'
  let comment = ''
  if (status === 'rejected') {
    try {
      const { value } = await ElMessageBox.prompt('请输入驳回原因', '驳回报名', { inputType: 'text' })
      comment = value || ''
    } catch { return }
  }
  try {
    await ElMessageBox.confirm(`确定${label}该报名？`, '确认')
  } catch { return }
  await api.post(`/admin/enrollments/${row.id}/review`, { status, review_comment: comment })
  ElMessage.success(`已${label}`)
  await fetchData()
}

const fetchData = async () => {
  loading.value = true
  try {
    const params = {}
    if (filterActivity.value) params.activity_id = filterActivity.value
    if (filterStatus.value) params.status_filter = filterStatus.value
    const res = await api.get('/admin/enrollments', { params })
    enrollments.value = res.data
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  const res = await api.get('/admin/activities')
  activities.value = res.data
  await fetchData()
})
</script>

<style scoped>
.admin-enrollments h2 { font-size: 20px; color: #303133; }
.page-toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 12px; }
.filters { display: flex; gap: 8px; }
</style>
