<template>
  <div class="login-container">
    <div class="login-card">
      <h2>线上活动报名审核系统</h2>
      <p class="subtitle">用户登录</p>
      <el-form :model="form" :rules="rules" ref="formRef" label-position="top">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="form.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :loading="loading" @click="handleLogin" style="width:100%">登录</el-button>
        </el-form-item>
      </el-form>
      <div class="link-row">
        还没有账号？<router-link to="/register">立即注册</router-link>
      </div>
      <div class="test-hint">
        <p>测试账号：管理员 admin / admin123</p>
        <p>普通用户 testuser / test123</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const formRef = ref(null)
const loading = ref(false)

const form = reactive({ username: '', password: '' })
const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    const res = await api.post('/auth/login', form)
    authStore.setAuth(res.data)
    if (res.data.user.role === 'admin') {
      router.push('/admin')
    } else {
      router.push('/')
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
.login-card {
  width: 400px;
  padding: 40px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.15);
}
h2 { text-align: center; color: #303133; margin-bottom: 4px; font-size: 20px; }
.subtitle { text-align: center; color: #909399; font-size: 14px; margin-bottom: 24px; }
.link-row { text-align: center; font-size: 14px; color: #909399; }
.link-row a { color: #409eff; }
.test-hint { margin-top: 16px; padding: 12px; background: #f0f9eb; border-radius: 4px; font-size: 12px; color: #67c23a; line-height: 1.8; }
</style>
