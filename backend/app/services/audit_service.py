from typing import Optional

from sqlalchemy.orm import Session

from app.models import AdminAuditLog


def log_admin_action(
    db: Session,
    admin_user_id: Optional[int],
    action: str,
    target_type: str,
    target_id: Optional[str] = None,
    details: Optional[str] = None,
) -> None:
    db.add(
        AdminAuditLog(
            admin_user_id=admin_user_id,
            action=action,
            target_type=target_type,
            target_id=str(target_id) if target_id is not None else None,
            details=details,
        )
    )
