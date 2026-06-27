"""
Pydantic 数据校验模型
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ===================== 用户相关 =====================

class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=50)
    name: str = Field(..., min_length=1, max_length=50)
    phone: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserInfo(BaseModel):
    id: int
    username: str
    role: str
    name: str
    phone: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserInfo


# ===================== 活动相关 =====================

class ActivityCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    location: Optional[str] = None
    activity_time: str
    max_participants: int = Field(default=50, ge=1)


class ActivityUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    location: Optional[str] = None
    activity_time: Optional[str] = None
    max_participants: Optional[int] = Field(None, ge=1)
    status: Optional[str] = None


class ActivityInfo(BaseModel):
    id: int
    title: str
    description: Optional[str]
    location: Optional[str]
    activity_time: datetime
    max_participants: int
    status: str
    created_by: int
    created_at: datetime
    enrolled_count: Optional[int] = 0

    class Config:
        from_attributes = True


# ===================== 报名相关 =====================

class EnrollRequest(BaseModel):
    activity_id: int


class EnrollReview(BaseModel):
    status: str = Field(..., pattern="^(approved|rejected)$")
    review_comment: Optional[str] = None


class EnrollmentInfo(BaseModel):
    id: int
    user_id: int
    activity_id: int
    status: str
    review_comment: Optional[str]
    enrolled_at: datetime
    user_name: Optional[str] = None
    activity_title: Optional[str] = None

    class Config:
        from_attributes = True


class EnrollStats(BaseModel):
    activity_id: int
    activity_title: str
    total_enrolled: int
    pending_count: int
    approved_count: int
    rejected_count: int
    max_participants: int
