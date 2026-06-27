"""
管理员路由 - 活动管理、报名审核、数据统计、用户管理
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import get_db
from models import (
    User, UserRole, Activity, ActivityStatus,
    Enrollment, EnrollStatus
)
from schemas import (
    ActivityCreate, ActivityUpdate, ActivityInfo, EnrollmentInfo,
    EnrollReview, EnrollStats
)
from auth import require_admin

router = APIRouter(prefix="/api/admin", tags=["管理员"])


# ===================== 活动管理 =====================

@router.get("/activities", response_model=List[ActivityInfo])
def admin_list_activities(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员查看所有活动（含已下架）"""
    activities = db.query(Activity).order_by(Activity.created_at.desc()).all()
    result = []
    for a in activities:
        enrolled_count = db.query(Enrollment).filter(
            Enrollment.activity_id == a.id,
            Enrollment.status.in_([EnrollStatus.PENDING, EnrollStatus.APPROVED])
        ).count()
        info = ActivityInfo.from_orm(a)
        info.enrolled_count = enrolled_count
        result.append(info)
    return result


@router.post("/activities", response_model=ActivityInfo)
def create_activity(
    data: ActivityCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员创建活动"""
    activity = Activity(
        title=data.title,
        description=data.description,
        location=data.location,
        activity_time=datetime.fromisoformat(data.activity_time),
        max_participants=data.max_participants,
        status=ActivityStatus.ACTIVE,
        created_by=admin.id
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return activity


@router.put("/activities/{activity_id}", response_model=ActivityInfo)
def update_activity(
    activity_id: int,
    data: ActivityUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员编辑活动"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")

    if data.title is not None:
        activity.title = data.title
    if data.description is not None:
        activity.description = data.description
    if data.location is not None:
        activity.location = data.location
    if data.activity_time is not None:
        activity.activity_time = datetime.fromisoformat(data.activity_time)
    if data.max_participants is not None:
        activity.max_participants = data.max_participants
    if data.status is not None:
        activity.status = ActivityStatus(data.status)

    db.commit()
    db.refresh(activity)
    return activity


# ===================== 报名审核 =====================

@router.get("/enrollments", response_model=List[EnrollmentInfo])
def admin_list_enrollments(
    activity_id: int = None,
    status_filter: str = None,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员查看所有报名记录"""
    query = db.query(Enrollment)
    if activity_id:
        query = query.filter(Enrollment.activity_id == activity_id)
    if status_filter:
        query = query.filter(Enrollment.status == EnrollStatus(status_filter))

    enrollments = query.order_by(Enrollment.enrolled_at.desc()).all()
    result = []
    for e in enrollments:
        info = EnrollmentInfo.from_orm(e)
        info.user_name = e.user.name if e.user else None
        info.activity_title = e.activity.title if e.activity else None
        result.append(info)
    return result


@router.post("/enrollments/{enrollment_id}/review")
def review_enrollment(
    enrollment_id: int,
    data: EnrollReview,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员审核报名"""
    enrollment = db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="报名记录不存在")

    if enrollment.status != EnrollStatus.PENDING:
        raise HTTPException(status_code=400, detail="该报名已审核，无法重复操作")

    enrollment.status = EnrollStatus(data.status)
    enrollment.review_comment = data.review_comment
    db.commit()

    return {"message": "审核完成", "status": data.status}


# ===================== 数据统计 =====================

@router.get("/stats", response_model=List[EnrollStats])
def get_activity_stats(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员查看各活动报名统计"""
    activities = db.query(Activity).order_by(Activity.created_at.desc()).all()
    result = []
    for a in activities:
        total = db.query(Enrollment).filter(
            Enrollment.activity_id == a.id
        ).count()
        pending = db.query(Enrollment).filter(
            Enrollment.activity_id == a.id,
            Enrollment.status == EnrollStatus.PENDING
        ).count()
        approved = db.query(Enrollment).filter(
            Enrollment.activity_id == a.id,
            Enrollment.status == EnrollStatus.APPROVED
        ).count()
        rejected = db.query(Enrollment).filter(
            Enrollment.activity_id == a.id,
            Enrollment.status == EnrollStatus.REJECTED
        ).count()

        result.append(EnrollStats(
            activity_id=a.id,
            activity_title=a.title,
            total_enrolled=total,
            pending_count=pending,
            approved_count=approved,
            rejected_count=rejected,
            max_participants=a.max_participants
        ))
    return result


# ===================== 用户管理 =====================

@router.get("/users")
def list_users(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """管理员查看所有用户"""
    users = db.query(User).order_by(User.created_at.desc()).all()
    return [{
        "id": u.id,
        "username": u.username,
        "name": u.name,
        "phone": u.phone,
        "role": u.role.value,
        "created_at": u.created_at.isoformat()
    } for u in users]
