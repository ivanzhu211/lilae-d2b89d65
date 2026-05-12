from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import create_access_token, hash_password, verify_password
from app.models.audit import AuditEvent
from app.models.user import Role, User


settings = get_settings()


def authenticate_user(db: Session, username: str, password: str) -> User | None:
    user = db.scalar(select(User).where(User.username == username))
    if not user or not user.is_active:
        return None

    now = datetime.now(timezone.utc)
    if user.locked_until and user.locked_until > now:
        return None

    if verify_password(password, user.password_hash):
        user.failed_login_attempts = 0
        user.locked_until = None
        db.add(user)
        db.commit()
        return user

    user.failed_login_attempts += 1
    if user.failed_login_attempts >= 5:
        user.locked_until = now + timedelta(minutes=15)
    db.add(user)
    db.commit()
    return None


def issue_token(user: User) -> str:
    return create_access_token(subject=str(user.id), role=user.role.value)


def create_user(db: Session, username: str, password: str, role: Role) -> User:
    user = User(username=username, password_hash=hash_password(password), role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def record_audit(db: Session, actor_user_id: int | None, action: str, target_type: str, target_id: str, details: dict) -> None:
    event = AuditEvent(
        actor_user_id=actor_user_id,
        action=action,
        target_type=target_type,
        target_id=target_id,
        details_json=str(details).replace("'", '"'),
    )
    db.add(event)
    db.commit()

