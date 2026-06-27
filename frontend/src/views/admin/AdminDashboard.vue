<template>
  <div class="dashboard" v-loading="loading">
    <h2>数据统计</h2>
    <div class="stat-cards">
      <el-card shadow="never" v-for="s in stats" :key="s.activity_id">
        <h3>{{ s.activity_title }}</h3>
        <div class="stat-grid">
          <div class="stat-item"><span class="num">{{ s.total_enrolled }}</span><span class="lbl">总报名</span></div>
          <div class="stat-item warn"><span class="num">{{ s.pending_count }}</span><span class="lbl">待审核</span></div>
          <div class="stat-item success"><span class="num">{{ s.approved_count }}</span><span class="lbl">已通过</span></div>
          <div class="stat-item danger"><span class="num">{{ s.rejected_count }}</span><span class="lbl">已驳回</span></div>
        </div>
        <div class="capacity">名额：{{ s.approved_count + s.pending_count }} / {{ s.max_participants }}</div>
      </el-card>
      <el-empty v-if="!loading && stats.length === 0" description="暂无统计数据" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api'

const stats = ref([])
const loading = ref(false)

onMounted(async () => {
  loading.value = true
  try {
    const res = await api.get('/admin/stats')
    stats.value = res.data
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.dashboard h2 { font-size: 20px; margin-bottom: 20px; color: #303133; }
.stat-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
.stat-cards h3 { font-size: 15px; margin-bottom: 12px; }
.stat-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.stat-item { text-align: center; padding: 8px; background: #f5f7fa; border-radius: 6px; }
.stat-item .num { display: block; font-size: 22px; font-weight: 600; }
.stat-item .lbl { font-size: 12px; color: #909399; }
.stat-item.warn .num { color: #e6a23c; }
.stat-item.success .num { color: #67c23a; }
.stat-item.danger .num { color: #f56c6c; }
.capacity { margin-top: 12px; font-size: 13px; color: #909399; text-align: center; }
</style>
