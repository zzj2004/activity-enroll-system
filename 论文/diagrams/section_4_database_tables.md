# 第四章 系统详细设计（数据库表）

## 4.1 数据库设计

根据第三章实体属性图，本系统共包含 **3 张核心数据库表**，分别为：用户表、活动表、报名表。  
下面按实体顺序给出表结构设计。

### 1) 用户表（user）

| 字段名 | 数据类型 | 是否必填 | 说明 |
|---|---|---|---|
| id | INTEGER | 是 | 用户主键，自增 |
| username | VARCHAR(50) | 是 | 用户名，唯一 |
| password | VARCHAR(200) | 是 | 登录密码 |
| role | VARCHAR(20) | 是 | 用户角色（user/admin） |
| name | VARCHAR(50) | 是 | 用户姓名 |
| phone | VARCHAR(20) | 否 | 联系电话 |
| created_at | DATETIME | 是 | 创建时间 |

### 2) 活动表（activity）

| 字段名 | 数据类型 | 是否必填 | 说明 |
|---|---|---|---|
| id | INTEGER | 是 | 活动主键，自增 |
| title | VARCHAR(100) | 是 | 活动标题 |
| description | TEXT | 否 | 活动描述 |
| location | VARCHAR(100) | 否 | 活动地点 |
| activity_time | DATETIME | 是 | 活动时间 |
| max_participants | INTEGER | 是 | 最大报名人数 |
| status | VARCHAR(20) | 是 | 活动状态（active/closed/full） |
| created_by | INTEGER | 是 | 创建者 ID，外键关联 user.id |
| created_at | DATETIME | 是 | 创建时间 |

### 3) 报名表（enrollment）

| 字段名 | 数据类型 | 是否必填 | 说明 |
|---|---|---|---|
| id | INTEGER | 是 | 报名主键，自增 |
| user_id | INTEGER | 是 | 报名用户 ID，外键关联 user.id |
| activity_id | INTEGER | 是 | 报名活动 ID，外键关联 activity.id |
| status | VARCHAR(20) | 是 | 报名状态（pending/approved/rejected/cancelled） |
| review_comment | VARCHAR(200) | 否 | 审核意见 |
| enrolled_at | DATETIME | 是 | 报名时间 |

## 4.2 数据库设计说明

1. 本系统数据库表数量与第三章实体属性图数量一致，均为 3 张，满足一一对应要求。  
2. 用户表记录系统用户与管理员信息，支持登录、权限控制与活动创建功能。  
3. 活动表保存活动的基本信息、状态与人数限制，是报名和审核功能的核心业务对象。  
4. 报名表用于表达用户与活动之间的业务关系，承担待审核、通过、拒绝、取消等状态流转。  
5. 外键关系主要包括：  
   - `activity.created_by -> user.id`  
   - `enrollment.user_id -> user.id`  
   - `enrollment.activity_id -> activity.id`
