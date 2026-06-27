"""
FastAPI 主入口 - 应用启动与路由注册
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import init_db
from routers import auth_router, activities, enrollments, admin

app = FastAPI(
    title="线上活动报名审核系统",
    description="基于 FastAPI + Vue3 的活动报名审核管理平台",
    version="1.0.0"
)

# CORS 跨域配置（允许前端 Vue3 开发服务器访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth_router.router)
app.include_router(activities.router)
app.include_router(enrollments.router)
app.include_router(admin.router)


@app.on_event("startup")
def on_startup():
    """应用启动时初始化数据库"""
    init_db()
    _seed_data()


@app.get("/")
def root():
    return {"message": "线上活动报名审核系统 API 运行中", "version": "1.0.0"}


def _seed_data():
    """首次启动时写入默认管理员账号和示例数据"""
    from database import SessionLocal
    from models import User, UserRole, Activity
    from auth import hash_password
    from datetime import datetime, timedelta

    db = SessionLocal()
    try:
        # 检查是否已有管理员
        admin_exists = db.query(User).filter(User.role == UserRole.ADMIN).first()
        if not admin_exists:
            db.add(User(
                username="admin",
                password=hash_password("admin123"),
                role=UserRole.ADMIN,
                name="系统管理员",
                phone="13800000000"
            ))
            db.commit()
            print("[初始化] 默认管理员账号已创建: admin / admin123")

        # 检查是否已有测试用户
        user_exists = db.query(User).filter(User.username == "testuser").first()
        if not user_exists:
            db.add(User(
                username="testuser",
                password=hash_password("test123"),
                role=UserRole.USER,
                name="测试用户",
                phone="13900000001"
            ))
            db.commit()
            print("[初始化] 测试用户已创建: testuser / test123")

        # 创建示例活动
        if db.query(Activity).count() == 0:
            admin_user = db.query(User).filter(User.role == UserRole.ADMIN).first()
            sample_activities = [
                Activity(
                    title="2024校园春季运动会",
                    description="一年一度的校园春季运动会，包含田径、球类等多项比赛。欢迎全校师生踊跃报名参加！",
                    location="校田径运动场",
                    activity_time=datetime.now() + timedelta(days=7),
                    max_participants=200,
                    created_by=admin_user.id
                ),
                Activity(
                    title="Python编程技术分享会",
                    description="由计算机协会组织的技术分享活动，主题为Python在数据分析中的实际应用。",
                    location="教学楼A栋301",
                    activity_time=datetime.now() + timedelta(days=14),
                    max_participants=60,
                    created_by=admin_user.id
                ),
                Activity(
                    title="校园歌手大赛",
                    description="第十五届校园歌手大赛，展现你的音乐才华！",
                    location="大学生活动中心",
                    activity_time=datetime.now() + timedelta(days=21),
                    max_participants=100,
                    created_by=admin_user.id
                ),
            ]

            # Import ActivityStatus to use the enum value
            from models import ActivityStatus
            for a in sample_activities:
                a.status = ActivityStatus.ACTIVE

            for a in sample_activities:
                db.add(a)
            db.commit()
            print("[初始化] 3 个示例活动已创建")
    finally:
        db.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
