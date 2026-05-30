from sqlalchemy.orm import Session
from .. import models, schemas
from datetime import datetime


def send_notification(
    db: Session,
    user_id: int,
    notification_type: str,
    title: str,
    content: str = None,
    sender_id: int = None,
    related_type: str = None,
    related_id: int = None
):
    notification = models.Notification(
        user_id=user_id,
        sender_id=sender_id,
        type=notification_type,
        title=title,
        content=content,
        related_type=related_type,
        related_id=related_id
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification


def send_approval_status_notification(
    db: Session,
    user_id: int,
    application_type: str,
    application_id: int,
    status: str,
    approver_id: int = None,
    reject_reason: str = None
):
    status_text = {
        "approved": "已通过",
        "rejected": "未通过",
        "returned": "已退回",
        "pending": "待审批"
    }.get(status, status)

    title = f"您的{application_type}申请{status_text}"
    
    if reject_reason:
        content = f"您的{application_type}申请{status_text}。原因：{reject_reason}"
    else:
        content = f"您的{application_type}申请{status_text}。"

    return send_notification(
        db=db,
        user_id=user_id,
        notification_type="approval_status",
        title=title,
        content=content,
        sender_id=approver_id,
        related_type=application_type,
        related_id=application_id
    )


def send_application_status_notification(
    db: Session,
    student_id: int,
    application_id: int,
    stage: str,
    status: str,
    approver_id: int = None,
    comment: str = None
):
    status_text = {
        "approved": "已通过",
        "rejected": "未通过",
        "pending": "待处理"
    }.get(status, status)

    title = f"您的报名申请{status_text}（{stage}）"
    
    if comment:
        content = f"您的报名申请在{stage}阶段{status_text}。评审意见：{comment}"
    else:
        content = f"您的报名申请在{stage}阶段{status_text}。"

    return send_notification(
        db=db,
        user_id=student_id,
        notification_type="approval_status",
        title=title,
        content=content,
        sender_id=approver_id,
        related_type="application",
        related_id=application_id
    )


def send_system_notification(
    db: Session,
    user_ids: list,
    title: str,
    content: str = None,
    sender_id: int = None
):
    notifications = []
    for user_id in user_ids:
        notification = models.Notification(
            user_id=user_id,
            sender_id=sender_id,
            type="system",
            title=title,
            content=content
        )
        db.add(notification)
        notifications.append(notification)
    db.commit()
    return notifications


def mark_notification_read(db: Session, notification_id: int, user_id: int):
    notification = db.query(models.Notification).filter(
        models.Notification.id == notification_id,
        models.Notification.user_id == user_id
    ).first()
    if notification:
        notification.is_read = True
        db.commit()
        db.refresh(notification)
    return notification


def mark_all_notifications_read(db: Session, user_id: int):
    db.query(models.Notification).filter(
        models.Notification.user_id == user_id,
        models.Notification.is_read == False
    ).update({"is_read": True}, synchronize_session=False)
    db.commit()


def get_user_notifications(db: Session, user_id: int, skip: int = 0, limit: int = 100, unread_only: bool = False):
    query = db.query(models.Notification).filter(models.Notification.user_id == user_id)
    if unread_only:
        query = query.filter(models.Notification.is_read == False)
    return query.order_by(models.Notification.created_at.desc()).offset(skip).limit(limit).all()


def get_unread_count(db: Session, user_id: int):
    return db.query(models.Notification).filter(
        models.Notification.user_id == user_id,
        models.Notification.is_read == False
    ).count()
