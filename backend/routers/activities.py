"""
活动路由 - 公开浏览接口
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import get_db
from models import Activity, ActivityStatus, Enrollment, EnrollStatus
from schemas import ActivityInfo

router = APIRouter(prefix="/api/activities", tags=["活动"])


@router.get("", response_model=List[ActivityInfo])
def list_activities(
    status: str = Query(None),
    db: Session = Depends(get_db)
):
    """浏览所有公开活动（仅显示进行中的活动）"""
    query = db.query(Activity).filter(Activity.status == ActivityStatus.ACTIVE)
    activities = query.order_by(Activity.created_at.desc()).all()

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


@router.get("/{activity_id}", response_model=ActivityInfo)
def get_activity(activity_id: int, db: Session = Depends(get_db)):
    """查看活动详情"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")

    enrolled_count = db.query(Enrollment).filter(
        Enrollment.activity_id == activity.id,
        Enrollment.status.in_([EnrollStatus.PENDING, EnrollStatus.APPROVED])
    ).count()

    info = ActivityInfo.from_orm(activity)
    info.enrolled_count = enrolled_count
    return info
