import { createRouter, createWebHistory } from 'vue-router'

const routes = [ // 定义前端页面路由与权限元信息
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { guest: true }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
    meta: { guest: true }
  },
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue')
  },
  {
    path: '/activity/:id',
    name: 'ActivityDetail',
    component: () => import('../views/ActivityDetail.vue')
  },
  {
    path: '/my-enrollments',
    name: 'MyEnrollments',
    component: () => import('../views/MyEnrollments.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/admin',
    component: () => import('../views/admin/AdminLayout.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
    children: [
      { path: '', name: 'AdminDashboard', component: () => import('../views/admin/AdminDashboard.vue') },
      { path: 'activities', name: 'AdminActivities', component: () => import('../views/admin/AdminActivities.vue') },
      { path: 'enrollments', name: 'AdminEnrollments', component: () => import('../views/admin/AdminEnrollments.vue') },
      { path: 'users', name: 'AdminUsers', component: () => import('../views/admin/AdminUsers.vue') }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => { // 前置守卫：登录与管理员权限校验
  const token = localStorage.getItem('token')
  const user = JSON.parse(localStorage.getItem('user') || 'null')

  if (to.meta.guest && token) {
    if (user?.role === 'admin') return next('/admin')
    return next('/')
  }

  if (to.meta.requiresAuth && !token) {
    return next('/login')
  }

  if (to.meta.requiresAdmin && user?.role !== 'admin') {
    return next('/')
  }

  next()
})

export default router
