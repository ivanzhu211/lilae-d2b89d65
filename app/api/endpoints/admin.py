from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.core.database import get_db
from app.models.audit import AuditEvent
from app.models.user import Role


router = APIRouter()


@router.get("/audit")
def recent_audit_events(
    db: Session = Depends(get_db),
    user=Depends(require_roles(Role.content_admin, Role.system_admin)),
) -> list[dict]:
    events = db.scalars(select(AuditEvent).order_by(AuditEvent.id.desc()).limit(20)).all()
    return [
        {
            "id": event.id,
            "action": event.action,
            "target_type": event.target_type,
            "target_id": event.target_id,
            "details": event.details_json,
        }
        for event in events
    ]

