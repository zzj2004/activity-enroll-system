# 线上活动报名审核系统（FastAPI + Vue3）

本项目是一个基于 **FastAPI + Vue3 + Element Plus** 的线上活动报名审核系统，支持普通用户报名活动、管理员审核报名、活动管理与数据统计等功能。

## 主要功能

### 普通用户
- 注册 / 登录
- 浏览活动列表
- 查看活动详情
- 提交报名
- 查看个人报名记录与审核状态

### 管理员
- 活动新增、编辑、上下架
- 报名审核（通过 / 驳回）
- 报名数据筛选与统计
- 用户管理

## 技术栈

- 前端：Vue3 + Vite + Element Plus + Vue Router + Pinia + Axios
- 后端：FastAPI + SQLAlchemy + SQLite
- 认证：JWT（python-jose + bcrypt）

## 项目结构（关键部分）

```text
活动报名审核系统/
├─ backend/                 # 后端 FastAPI 项目
│  ├─ main.py               # 启动入口
│  ├─ auth.py               # JWT 认证
│  ├─ models.py             # 数据库模型
│  ├─ schemas.py            # 数据校验模型
│  ├─ database.py           # 数据库配置
│  ├─ requirements.txt      # Python 依赖
│  └─ routers/              # 接口路由
│     ├─ auth_router.py
│     ├─ activities.py
│     ├─ enrollments.py
│     └─ admin.py
└─ frontend/                # 前端 Vue3 项目
   ├─ package.json
   ├─ vite.config.js
   └─ src/
      ├─ api/index.js
      ├─ router/index.js
      ├─ stores/auth.js
      └─ views/...
```

## 本地启动方式

### 1. 启动后端

```bash
cd backend
python -m venv venv
# Windows PowerShell
.\venv\Scripts\activate
# Windows CMD
# venv\Scripts\activate

pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

后端启动后访问接口文档：
- http://127.0.0.1:8000/docs

### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端默认访问地址：
- http://localhost:5173

## 默认测试账号

- 管理员：`admin` / `admin123`
- 普通用户：`testuser` / `test123`

> 以上账号仅用于本地演示环境。

## 常见问题

- 如果前端提示导入路径错误，请确认 `src/views/admin/AdminLayout.vue` 中的 store 路径是否正确。
- 如果后端安装依赖报代理错误，可在当前终端临时关闭代理或设置直连后重试。
- 本地演示数据库为 SQLite，文件位于 `backend/activity_system.db`。

## 说明

本项目主要用于课程设计演示，包含：
- 前后端分离实现
- 角色权限控制
- 活动报名与审核流程
- 管理端统计与管理页面

## GitHub 仓库

- 仓库地址：https://github.com/zzj2004/activity-enroll-system
