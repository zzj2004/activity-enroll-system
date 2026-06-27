<template>
  <div class="admin-activities" v-loading="loading">
    <div class="page-toolbar">
      <h2>活动管理</h2>
      <el-button type="primary" @click="openDialog()">新增活动</el-button>
    </div>
    <el-table :data="activities" stripe>
      <el-table-column prop="title" label="活动名称" min-width="160" />
      <el-table-column prop="location" label="地点" width="120" />
      <el-table-column label="活动时间" width="170">
        <template #default="{ row }">{{ formatTime(row.activity_time) }}</template>
      </el-table-column>
      <el-table-column label="报名/名额" width="110">
        <template #default="{ row }">{{ row.enrolled_count }} / {{ row.max_participants }}</template>
      </el-table-column>
      <el-table-column label="状态" width="90">
        <template #default="{ row }">
          <el-tag :type="row.status === 'active' ? 'success' : 'info'">{{ row.status === 'active' ? '进行中' : '已下架' }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="{ row }">
          <el-button size="small" text type="primary" @click="openDialog(row)">编辑</el-button>
          <el-button
            size="small" text
            :type="row.status === 'active' ? 'warning' : 'success'"
            @click="toggleStatus(row)"
          >{{ row.status === 'active' ? '下架' : '上架' }}</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="editing ? '编辑活动' : '新增活动'" width="520px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="90px">
        <el-form-item label="活动名称" prop="title">
          <el-input v-model="form.title" />
        </el-form-item>
        <el-form-item label="活动介绍" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="3" />
        </el-form-item>
        <el-form-item label="活动地点" prop="location">
          <el-input v-model="form.location" />
        </el-form-item>
        <el-form-item label="活动时间" prop="activity_time">
          <el-date-picker v-model="form.activity_time" type="datetime" placeholder="选择时间" value-format="YYYY-MM-DDTHH:mm:ss" style="width:100%" />
        </el-form-item>
        <el-form-item label="最大名额" prop="max_participants">
          <el-input-number v-model="form.max_participants" :min="1" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="saving" @click="handleSave">{{ editing ? '保存' : '创建' }}</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '../../api'

const activities = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const saving = ref(false)
const editing = ref(null)
const formRef = ref(null)

const form = reactive({
  title: '', description: '', location: '',
  activity_time: '', max_participants: 50
})

const rules = {
  title: [{ required: true, message: '请输入活动名称', trigger: 'blur' }],
  activity_time: [{ required: true, message: '请选择活动时间', trigger: 'change' }]
}

const formatTime = (t) => {
  if (!t) return ''
  const d = new Date(t)
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`
}

const openDialog = (row = null) => {
  editing.value = row
  if (row) {
    Object.assign(form, {
      title: row.title,
      description: row.description || '',
      location: row.location || '',
      activity_time: row.activity_time,
      max_participants: row.max_participants
    })
  } else {
    form.title = ''; form.description = ''; form.location = ''
    form.activity_time = ''; form.max_participants = 50
  }
  dialogVisible.value = true
}

const handleSave = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  saving.value = true
  try {
    if (editing.value) {
      await api.put(`/admin/activities/${editing.value.id}`, form)
      ElMessage.success('活动已更新')
    } else {
      await api.post('/admin/activities', form)
      ElMessage.success('活动已创建')
    }
    dialogVisible.value = false
    await fetchActivities()
  } finally {
    saving.value = false
  }
}

const toggleStatus = async (row) => {
  const newStatus = row.status === 'active' ? 'closed' : 'active'
  try {
    await ElMessageBox.confirm(`确定${newStatus === 'active' ? '上架' : '下架'}该活动？`, '确认')
  } catch { return }
  await api.put(`/admin/activities/${row.id}`, { status: newStatus })
  ElMessage.success('状态已更新')
  await fetchActivities()
}

const fetchActivities = async () => {
  loading.value = true
  try {
    const res = await api.get('/admin/activities')
    activities.value = res.data
  } finally {
    loading.value = false
  }
}

onMounted(fetchActivities)
</script>

<style scoped>
.admin-activities h2 { font-size: 20px; color: #303133; }
.page-toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
</style>
