"""
数据库模型定义 - 用户表、活动表、报名表
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from database import Base


class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"


class ActivityStatus(str, enum.Enum):
    ACTIVE = "active"       # 进行中
    CLOSED = "closed"       # 已下架
    FULL = "full"           # 名额已满


class EnrollStatus(str, enum.Enum):
    PENDING = "pending"         # 待审核
    APPROVED = "approved"       # 审核通过
    REJECTED = "rejected"       # 审核驳回
    CANCELLED = "cancelled"     # 用户取消


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password = Column(String(200), nullable=False)
    role = Column(SAEnum(UserRole), default=UserRole.USER, nullable=False)
    name = Column(String(50), nullable=False)
    phone = Column(String(20), nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    enrollments = relationship("Enrollment", back_populates="user")


class Activity(Base):
    __tablename__ = "activity"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    location = Column(String(100), nullable=True)
    activity_time = Column(DateTime, nullable=False)
    max_participants = Column(Integer, nullable=False, default=50)
    status = Column(SAEnum(ActivityStatus), default=ActivityStatus.ACTIVE, nullable=False)
    created_by = Column(Integer, ForeignKey("user.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    creator = relationship("User", foreign_keys=[created_by])
    enrollments = relationship("Enrollment", back_populates="activity")


class Enrollment(Base):
    __tablename__ = "enrollment"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    activity_id = Column(Integer, ForeignKey("activity.id"), nullable=False)
    status = Column(SAEnum(EnrollStatus), default=EnrollStatus.PENDING, nullable=False)
    review_comment = Column(String(200), nullable=True)
    enrolled_at = Column(DateTime, default=datetime.now)

    user = relationship("User", back_populates="enrollments")
    activity = relationship("Activity", back_populates="enrollments")
