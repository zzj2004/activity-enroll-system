"""
报名路由 - 用户报名操作
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models import Activity, ActivityStatus, Enrollment, EnrollStatus, User
from schemas import EnrollRequest, EnrollmentInfo
from auth import get_current_user

router = APIRouter(prefix="/api/enrollments", tags=["报名"])


@router.post("", response_model=EnrollmentInfo)
def create_enrollment(
    data: EnrollRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """用户提交报名"""
    activity = db.query(Activity).filter(Activity.id == data.activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    if activity.status != ActivityStatus.ACTIVE:
        raise HTTPException(status_code=400, detail="该活动当前不可报名")

    existing = db.query(Enrollment).filter(
        Enrollment.user_id == current_user.id,
        Enrollment.activity_id == data.activity_id,
        Enrollment.status.in_([EnrollStatus.PENDING, EnrollStatus.APPROVED])
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="您已报名该活动，请勿重复报名")

    enrolled_count = db.query(Enrollment).filter(
        Enrollment.activity_id == data.activity_id,
        Enrollment.status.in_([EnrollStatus.PENDING, EnrollStatus.APPROVED])
    ).count()
    if enrolled_count >= activity.max_participants:
        activity.status = ActivityStatus.FULL
        db.commit()
        raise HTTPException(status_code=400, detail="活动名额已满")

    enrollment = Enrollment(
        user_id=current_user.id,
        activity_id=data.activity_id,
        status=EnrollStatus.PENDING
    )
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    result = EnrollmentInfo.from_orm(enrollment)
    result.user_name = current_user.name
    result.activity_title = activity.title
    return result


@router.get("/my", response_model=List[EnrollmentInfo])
def get_my_enrollments(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """查看我的报名记录"""
    enrollments = db.query(Enrollment).filter(
        Enrollment.user_id == current_user.id
    ).order_by(Enrollment.enrolled_at.desc()).all()

    result = []
    for e in enrollments:
        info = EnrollmentInfo.from_orm(e)
        info.user_name = current_user.name
        info.activity_title = e.activity.title if e.activity else None
        result.append(info)
    return result


@router.post("/{enrollment_id}/cancel")
def cancel_enrollment(
    enrollment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """取消报名（仅待审核状态可取消）"""
    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id,
        Enrollment.user_id == current_user.id
    ).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="报名记录不存在")

    if enrollment.status != EnrollStatus.PENDING:
        raise HTTPException(status_code=400, detail="仅待审核状态的报名可取消")

    enrollment.status = EnrollStatus.CANCELLED
    db.commit()
    return {"message": "报名已取消"}
