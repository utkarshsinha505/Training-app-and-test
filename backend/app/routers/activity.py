from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ActivityLog, Topic, User
from app.schemas import ActivityLogCreateRequest
from app.security import get_current_user

router = APIRouter(prefix="/api/activity", tags=["Activity Monitoring"])

HIGH_SEVERITY_EVENTS = {
    "print_attempt",
    "screenshot_shortcut_detected",
    "display_capture_detected",
    "copy_attempt",
    "paste_attempt",
}
SUSPICIOUS_INDICATOR_EVENTS = {
    "screenshot_shortcut_detected",
    "display_capture_detected",
    "tab_switch",
    "window_blur",
    "fullscreen_exit",
    "navigation_away",
    "quiz_page_refresh",
}


@router.post("/log")
def record_activity_event(
    payload: ActivityLogCreateRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    track_id = payload.track_id
    module_id = payload.module_id
    if payload.topic_id and (track_id is None or module_id is None):
        topic = db.query(Topic).filter(Topic.id == payload.topic_id).first()
        if topic:
            track_id = track_id or topic.track_id
            module_id = module_id or topic.module_id

    category = payload.category
    if payload.event_type in SUSPICIOUS_INDICATOR_EVENTS and category == "confirmed_browser_event":
        # Keep caller distinction when explicitly set; both categories are preserved accurately
        pass

    severity = payload.severity
    if payload.event_type in HIGH_SEVERITY_EVENTS and severity == "low":
        severity = "high"

    entry = ActivityLog(
        user_id=current_user.id,
        track_id=track_id,
        module_id=module_id,
        topic_id=payload.topic_id,
        quiz_id=payload.quiz_id,
        attempt_id=payload.attempt_id,
        event_type=payload.event_type,
        category=category,
        severity=severity,
        details=payload.details,
        user_agent=request.headers.get("user-agent", "")[:400],
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return {"id": entry.id, "recorded": True, "created_at": entry.created_at}
