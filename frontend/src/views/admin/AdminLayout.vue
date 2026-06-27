<template>
  <div class="admin-layout">
    <aside class="sidebar">
      <div class="logo">后台管理</div>
      <el-menu :default-active="activeMenu" router background-color="#304156" text-color="#bfcbd9" active-text-color="#409eff">
        <el-menu-item index="/admin">
          <el-icon><DataAnalysis /></el-icon>
          <span>数据统计</span>
        </el-menu-item>
        <el-menu-item index="/admin/activities">
          <el-icon><List /></el-icon>
          <span>活动管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/enrollments">
          <el-icon><Checked /></el-icon>
          <span>报名审核</span>
        </el-menu-item>
        <el-menu-item index="/admin/users">
          <el-icon><User /></el-icon>
          <span>用户管理</span>
        </el-menu-item>
      </el-menu>
      <div class="sidebar-footer">
        <el-button text style="color:#bfcbd9" @click="handleLogout">退出登录</el-button>
        <el-button text style="color:#bfcbd9" @click="$router.push('/')">返回前台</el-button>
      </div>
    </aside>
    <div class="admin-main">
      <router-view />
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../../stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const activeMenu = computed(() => route.path)

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.admin-layout { display: flex; min-height: 100vh; }
.sidebar { width: 220px; background: #304156; display: flex; flex-direction: column; flex-shrink: 0; }
.logo { height: 56px; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 16px; font-weight: 600; border-bottom: 1px solid rgba(255,255,255,0.1); }
.sidebar-footer { margin-top: auto; padding: 16px; display: flex; flex-direction: column; gap: 8px; border-top: 1px solid rgba(255,255,255,0.1); }
.admin-main { flex: 1; padding: 24px; background: #f0f2f5; overflow-y: auto; }
</style>
