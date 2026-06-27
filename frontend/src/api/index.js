import axios from 'axios'
import { ElMessage } from 'element-plus'
import router from '../router'

const api = axios.create({ // 创建 Axios 实例，统一前缀与超时时间
  baseURL: '/api',
  timeout: 10000
})

api.interceptors.request.use(config => { // 请求拦截：自动注入 Token
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

api.interceptors.response.use( // 响应拦截：统一错误提示与 401 跳转
  response => response,
  error => {
    const msg = error.response?.data?.detail || '请求失败'
    ElMessage.error(msg)
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      router.push('/login')
    }
    return Promise.reject(error)
  }
)

export default api
