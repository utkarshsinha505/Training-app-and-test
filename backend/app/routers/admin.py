import csv
import io
from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import (
    ActivityLog,
    AdminAuditLog,
    AnswerOption,
    LearningResource,
    Module,
    Question,
    Quiz,
    QuizAttempt,
    RetakeApproval,
    Role,
    Topic,
    TopicProgress,
    TrackAssignment,
    TrainingTrack,
    User,
)
from app.schemas import (
    AdminAddResourceRequest,
    AdminAssignTracksRequest,
    AdminBulkImportQuestionsRequest,
    AdminCreateQuestionRequest,
    AdminCreateUserRequest,
    AdminResetPasswordRequest,
    AdminUpdateQuestionRequest,
    AdminUpdateQuizRequest,
    AdminUpdateTopicRequest,
    AdminUpdateUserRequest,
)
from app.security import hash_password, require_admin
from app.services.audience_helper import classify_topic_audience, get_track_audience_meta
from app.services.audit_service import log_admin_action
from app.services.csv_importer import detect_and_import_csv
from app.services.quiz_service import compute_effective_quiz_status

router = APIRouter(prefix="/api/admin", tags=["Admin"])


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _csv_response(filename: str, headers: list[str], rows: list[list]) -> StreamingResponse:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(headers)
    writer.writerows(rows)
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


# ---------- Overview ----------
@router.get("/overview")
def admin_overview(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    trainee_role = db.query(Role).filter(Role.name == "trainee").first()
    total_users = db.query(User).count()
    total_trainees = db.query(User).filter(User.role_id == trainee_role.id).count() if trainee_role else 0
    active_users = db.query(User).filter(User.is_active == True).count()  # noqa: E712

    track1 = db.query(TrainingTrack).filter(TrainingTrack.slug == "track-1-sap-joule").first()
    track2 = db.query(TrainingTrack).filter(TrainingTrack.slug == "track-2-sap-btp-clean-core").first()

    track1_participants = (
        db.query(TrackAssignment).filter(TrackAssignment.track_id == track1.id).count() if track1 else 0
    )
    track2_participants = (
        db.query(TrackAssignment).filter(TrackAssignment.track_id == track2.id).count() if track2 else 0
    )

    # Calculate total assigned topic slots vs completed topic slots for trainees
    assignments = db.query(TrackAssignment).all()
    topics_per_track = dict(
        db.query(Topic.track_id, func.count(Topic.id)).group_by(Topic.track_id).all()
    )
    total_assigned_topics = sum(topics_per_track.get(a.track_id, 0) for a in assignments)
    completed_topics = (
        db.query(TopicProgress)
        .join(User, TopicProgress.user_id == User.id)
        .filter(TopicProgress.is_completed == True)  # noqa: E712
        .count()
    )
    pending_topics = max(0, total_assigned_topics - completed_topics)
    completion_pct = round((completed_topics / total_assigned_topics) * 100, 1) if total_assigned_topics else 0.0

    completed_attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.status.in_(["submitted", "expired"]))
        .all()
    )
    total_graded = len(completed_attempts)
    passed_count = sum(1 for a in completed_attempts if a.passed)
    failed_count = total_graded - passed_count
    pass_rate = round((passed_count / total_graded) * 100, 1) if total_graded else 0.0
    fail_rate = round((failed_count / total_graded) * 100, 1) if total_graded else 0.0

    suspicious_events = db.query(ActivityLog).count()
    high_severity_events = db.query(ActivityLog).filter(ActivityLog.severity == "high").count()

    total_reading_seconds = db.query(func.coalesce(func.sum(TopicProgress.total_active_seconds), 0)).scalar() or 0

    return {
        "total_users": total_users,
        "total_trainees": total_trainees,
        "active_users": active_users,
        "track1_participants": track1_participants,
        "track2_participants": track2_participants,
        "training_completion_percentage": completion_pct,
        "completed_topics_count": completed_topics,
        "pending_topics_count": pending_topics,
        "total_graded_attempts": total_graded,
        "quiz_pass_rate": pass_rate,
        "quiz_failure_rate": fail_rate,
        "suspicious_activity_events": suspicious_events,
        "high_severity_events": high_severity_events,
        "total_active_reading_minutes": round(total_reading_seconds / 60, 1),
    }


# ---------- User Management ----------
@router.get("/users")
def list_users(
    search: Optional[str] = Query(default=None),
    role: Optional[str] = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = (
        db.query(User)
        .options(
            joinedload(User.role),
            joinedload(User.track_assignments).joinedload(TrackAssignment.track),
        )
        .order_by(User.created_at.desc())
    )
    users = q.all()
    result = []
    for u in users:
        r_name = u.role.name if u.role else "trainee"
        if role and r_name != role:
            continue
        if search:
            s = search.lower()
            if s not in u.full_name.lower() and s not in u.email.lower():
                continue
        result.append(
            {
                "id": u.id,
                "email": u.email,
                "full_name": u.full_name,
                "role": r_name,
                "is_active": u.is_active,
                "created_at": u.created_at,
                "last_login_at": u.last_login_at,
                "assigned_tracks": [
                    {"id": ta.track.id, "slug": ta.track.slug, "title": ta.track.title}
                    for ta in u.track_assignments
                    if ta.track
                ],
            }
        )
    return result


@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(
    payload: AdminCreateUserRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    email = payload.email.lower().strip()
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="A user with this email already exists.")

    role = db.query(Role).filter(Role.name == payload.role).first()
    if not role:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid role.")

    user = User(
        email=email,
        full_name=payload.full_name.strip(),
        password_hash=hash_password(payload.password),
        role_id=role.id,
        is_active=True,
    )
    db.add(user)
    db.flush()

    assigned_tracks = []
    if payload.track_ids:
        tracks = db.query(TrainingTrack).filter(TrainingTrack.id.in_(payload.track_ids)).all()
        for t in tracks:
            db.add(TrackAssignment(user_id=user.id, track_id=t.id, assigned_by_id=admin.id))
            assigned_tracks.append({"id": t.id, "slug": t.slug, "title": t.title})

    log_admin_action(
        db,
        admin.id,
        "CREATE_USER",
        "user",
        str(user.id),
        f"Created {payload.role} account for {email} with tracks {payload.track_ids}",
    )
    db.commit()
    db.refresh(user)
    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": payload.role,
        "is_active": user.is_active,
        "assigned_tracks": assigned_tracks,
    }


@router.put("/users/{user_id}")
def update_user(
    user_id: int,
    payload: AdminUpdateUserRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).options(joinedload(User.role)).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    if payload.email is not None:
        new_email = payload.email.lower().strip()
        existing = db.query(User).filter(User.email == new_email, User.id != user.id).first()
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already in use.")
        user.email = new_email
    if payload.full_name is not None:
        user.full_name = payload.full_name.strip()
    if payload.role is not None:
        role = db.query(Role).filter(Role.name == payload.role).first()
        if not role:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid role.")
        user.role_id = role.id
    if payload.is_active is not None:
        if user.id == admin.id and not payload.is_active:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot disable your own admin account.")
        user.is_active = payload.is_active

    log_admin_action(db, admin.id, "UPDATE_USER", "user", str(user.id), f"Updated user {user.email}")
    db.commit()
    db.refresh(user)
    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role.name if user.role else "trainee",
        "is_active": user.is_active,
    }


@router.post("/users/{user_id}/reset-password")
def reset_user_password(
    user_id: int,
    payload: AdminResetPasswordRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    user.password_hash = hash_password(payload.new_password)
    log_admin_action(db, admin.id, "RESET_PASSWORD", "user", str(user.id), f"Reset password for {user.email}")
    db.commit()
    return {"message": "Password reset successfully."}


@router.put("/users/{user_id}/tracks")
def assign_user_tracks(
    user_id: int,
    payload: AdminAssignTracksRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    valid_tracks = db.query(TrainingTrack).filter(TrainingTrack.id.in_(payload.track_ids)).all()
    valid_ids = {t.id for t in valid_tracks}

    existing = db.query(TrackAssignment).filter(TrackAssignment.user_id == user.id).all()
    existing_ids = {ta.track_id for ta in existing}

    for ta in existing:
        if ta.track_id not in valid_ids:
            db.delete(ta)
    for tid in valid_ids - existing_ids:
        db.add(TrackAssignment(user_id=user.id, track_id=tid, assigned_by_id=admin.id))

    log_admin_action(
        db,
        admin.id,
        "ASSIGN_TRACKS",
        "user",
        str(user.id),
        f"Assigned track IDs {sorted(valid_ids)} to {user.email}",
    )
    db.commit()
    return {
        "user_id": user.id,
        "assigned_tracks": [{"id": t.id, "slug": t.slug, "title": t.title} for t in valid_tracks],
    }


@router.post("/users/{user_id}/quizzes/{quiz_id}/approve-retake")
def approve_user_retake(
    user_id: int,
    quiz_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not user or not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User or quiz not found.")

    approval = RetakeApproval(user_id=user.id, quiz_id=quiz.id, approved_by_id=admin.id)
    db.add(approval)
    log_admin_action(
        db,
        admin.id,
        "APPROVE_RETAKE",
        "quiz",
        str(quiz.id),
        f"Approved retake for user {user.email} on quiz {quiz.title}",
    )
    db.commit()
    db.refresh(approval)
    return {"approval_id": approval.id, "user_id": user.id, "quiz_id": quiz.id, "approved_at": approval.approved_at}


@router.get("/users/{user_id}/performance")
def get_user_performance(
    user_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = (
        db.query(User)
        .options(
            joinedload(User.role),
            joinedload(User.track_assignments).joinedload(TrackAssignment.track),
        )
        .filter(User.id == user_id)
        .first()
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    progress_map = {
        tp.topic_id: tp
        for tp in db.query(TopicProgress).filter(TopicProgress.user_id == user.id).all()
    }
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == user.id)
        .order_by(QuizAttempt.started_at.desc())
        .all()
    )
    attempts_by_quiz: dict[int, list[QuizAttempt]] = {}
    for a in attempts:
        if a.status in ("submitted", "expired"):
            attempts_by_quiz.setdefault(a.quiz_id, []).append(a)

    tracks_detail = []
    for ta in user.track_assignments:
        track = (
            db.query(TrainingTrack)
            .options(joinedload(TrainingTrack.modules).joinedload(Module.topics).joinedload(Topic.quiz))
            .filter(TrainingTrack.id == ta.track_id)
            .first()
        )
        if not track:
            continue
        topic_rows = []
        for mod in sorted(track.modules, key=lambda m: m.sort_order):
            for t in sorted(mod.topics, key=lambda x: x.sort_order):
                prog = progress_map.get(t.id)
                q_attempts = attempts_by_quiz.get(t.quiz.id, []) if t.quiz else []
                eff = compute_effective_quiz_status(t.quiz, q_attempts) if t.quiz else None
                topic_rows.append(
                    {
                        "topic_id": t.id,
                        "module_title": mod.title,
                        "topic_code": t.topic_code,
                        "topic_title": t.title,
                        "is_completed": bool(prog and prog.is_completed),
                        "completed_at": prog.completed_at if prog else None,
                        "visit_count": prog.visit_count if prog else 0,
                        "actual_reading_seconds": prog.total_active_seconds if prog else 0,
                        "estimated_reading_minutes": t.estimated_reading_minutes,
                        "quiz_id": t.quiz.id if t.quiz else None,
                        "quiz_attempts_count": len(q_attempts),
                        "quiz_status": eff["status"] if eff else "not_attempted",
                        "latest_score": eff["latest_score_percentage"] if eff else None,
                        "best_score": eff["best_score_percentage"] if eff else None,
                    }
                )
        tracks_detail.append(
            {
                "track_id": track.id,
                "track_title": track.title,
                "topics": topic_rows,
            }
        )

    recent_activity = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == user.id)
        .order_by(ActivityLog.created_at.desc())
        .limit(50)
        .all()
    )

    return {
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role.name if user.role else "trainee",
            "is_active": user.is_active,
            "last_login_at": user.last_login_at,
        },
        "tracks": tracks_detail,
        "attempts": [
            {
                "attempt_id": a.id,
                "quiz_id": a.quiz_id,
                "topic_id": a.topic_id,
                "attempt_number": a.attempt_number,
                "status": a.status,
                "result_label": "PASS" if a.passed else ("FAIL" if a.passed is False else "IN_PROGRESS"),
                "score_marks": a.score_marks,
                "max_marks": a.max_marks,
                "score_percentage": a.score_percentage,
                "time_taken_seconds": a.time_taken_seconds,
                "started_at": a.started_at,
                "submitted_at": a.submitted_at,
                "auto_submitted": a.auto_submitted,
            }
            for a in attempts
        ],
        "activity_logs": [
            {
                "id": al.id,
                "event_type": al.event_type,
                "category": al.category,
                "severity": al.severity,
                "topic_id": al.topic_id,
                "quiz_id": al.quiz_id,
                "details": al.details,
                "created_at": al.created_at,
            }
            for al in recent_activity
        ],
    }


# ---------- Track, Curriculum, Topic & Resource Management ----------
@router.get("/tracks")
def list_admin_tracks(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    tracks = (
        db.query(TrainingTrack)
        .options(
            joinedload(TrainingTrack.modules)
            .joinedload(Module.topics)
            .joinedload(Topic.quiz)
            .joinedload(Quiz.questions),
            joinedload(TrainingTrack.modules)
            .joinedload(Module.topics)
            .joinedload(Topic.resources),
        )
        .order_by(TrainingTrack.sort_order.asc())
        .all()
    )

    result = []
    for track in tracks:
        modules_out = []
        total_topics = 0
        for mod in sorted(track.modules, key=lambda m: m.sort_order):
            topics_out = []
            for t in sorted(mod.topics, key=lambda x: x.sort_order):
                total_topics += 1
                q_count = len([q for q in t.quiz.questions if q.is_active]) if t.quiz else 0
                topics_out.append(
                    {
                        "id": t.id,
                        "topic_code": t.topic_code,
                        "sort_order": t.sort_order,
                        "title": t.title,
                        "short_description": t.short_description,
                        "learning_objectives": t.learning_objectives,
                        "target_audience": t.target_audience,
                        "audience_category": classify_topic_audience(t.target_audience, track.slug),
                        "difficulty_level": t.difficulty_level,
                        "priority": t.priority,
                        "business_relevance": t.business_relevance,
                        "certification_reference": t.certification_reference,
                        "curriculum_notes": t.curriculum_notes,
                        "sharepoint_doc_ref": t.sharepoint_doc_ref,
                        "has_learning_content": t.has_learning_content,
                        "learning_content": t.learning_content,
                        "computed_word_count": t.computed_word_count,
                        "manual_estimated_minutes": t.manual_estimated_minutes,
                        "estimated_reading_minutes": t.estimated_reading_minutes,
                        "resources": [
                            {
                                "id": r.id,
                                "title": r.title,
                                "resource_format": r.resource_format,
                                "url": r.url,
                                "resource_kind": r.resource_kind,
                            }
                            for r in sorted(t.resources, key=lambda x: x.sort_order)
                        ],
                        "quiz": (
                            {
                                "id": t.quiz.id,
                                "title": t.quiz.title,
                                "time_limit_minutes": t.quiz.time_limit_minutes,
                                "questions_per_attempt": t.quiz.questions_per_attempt,
                                "marks_per_question": t.quiz.marks_per_question,
                                "passing_percentage": t.quiz.passing_percentage,
                                "max_attempts": t.quiz.max_attempts,
                                "cooldown_minutes": t.quiz.cooldown_minutes,
                                "require_admin_approval": t.quiz.require_admin_approval,
                                "scoring_policy": t.quiz.scoring_policy,
                                "active_question_count": q_count,
                            }
                            if t.quiz
                            else None
                        ),
                    }
                )
            modules_out.append(
                {
                    "id": mod.id,
                    "module_number": mod.module_number,
                    "title": mod.title,
                    "sort_order": mod.sort_order,
                    "topics": topics_out,
                }
            )
        aud_meta = get_track_audience_meta(track.slug)
        result.append(
            {
                "id": track.id,
                "slug": track.slug,
                "code": track.code,
                "title": track.title,
                "subtitle": track.subtitle,
                "audience_label": aud_meta["audience_label"],
                "primary_focus": aud_meta["primary_focus"],
                "focus_description": aud_meta["focus_description"],
                "source_csv_filename": track.source_csv_filename,
                "total_modules": len(modules_out),
                "total_topics": total_topics,
                "modules": modules_out,
            }
        )
    return result


@router.put("/topics/{topic_id}")
def update_topic_content(
    topic_id: int,
    payload: AdminUpdateTopicRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")

    if payload.learning_content is not None:
        cleaned = payload.learning_content.strip()
        topic.learning_content = cleaned if cleaned else None
        topic.computed_word_count = len(cleaned.split()) if cleaned else 0
        topic.learning_content_updated_at = utcnow()
    if payload.manual_estimated_minutes is not None:
        topic.manual_estimated_minutes = payload.manual_estimated_minutes
    if payload.short_description is not None:
        topic.short_description = payload.short_description.strip()
    if payload.learning_objectives is not None:
        topic.learning_objectives = payload.learning_objectives.strip()

    log_admin_action(
        db,
        admin.id,
        "UPDATE_TOPIC_CONTENT",
        "topic",
        str(topic.id),
        f"Updated learning content / reading estimate for topic {topic.topic_code}: {topic.title}",
    )
    db.commit()
    db.refresh(topic)
    return {
        "id": topic.id,
        "topic_code": topic.topic_code,
        "title": topic.title,
        "has_learning_content": topic.has_learning_content,
        "learning_content": topic.learning_content,
        "computed_word_count": topic.computed_word_count,
        "manual_estimated_minutes": topic.manual_estimated_minutes,
        "estimated_reading_minutes": topic.estimated_reading_minutes,
    }


@router.post("/topics/{topic_id}/upload-content")
async def upload_topic_content_file(
    topic_id: int,
    file: UploadFile = File(...),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")

    raw = await file.read()
    try:
        text = raw.decode("utf-8-sig").strip()
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file must be UTF-8 plain text or Markdown (.md / .txt).",
        )
    if not text:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Uploaded file is empty.")

    topic.learning_content = text
    topic.computed_word_count = len(text.split())
    topic.learning_content_updated_at = utcnow()
    log_admin_action(
        db,
        admin.id,
        "UPLOAD_TOPIC_CONTENT",
        "topic",
        str(topic.id),
        f"Uploaded {file.filename} ({topic.computed_word_count} words) to topic {topic.topic_code}",
    )
    db.commit()
    db.refresh(topic)
    return {
        "id": topic.id,
        "computed_word_count": topic.computed_word_count,
        "estimated_reading_minutes": topic.estimated_reading_minutes,
        "has_learning_content": topic.has_learning_content,
    }


@router.post("/topics/{topic_id}/resources", status_code=status.HTTP_201_CREATED)
def add_topic_resource(
    topic_id: int,
    payload: AdminAddResourceRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")

    max_order = (
        db.query(func.coalesce(func.max(LearningResource.sort_order), 0))
        .filter(LearningResource.topic_id == topic.id)
        .scalar()
        or 0
    )
    res = LearningResource(
        topic_id=topic.id,
        title=payload.title.strip(),
        resource_format=payload.resource_format,
        url=payload.url.strip() if payload.url else None,
        resource_kind="admin_added",
        sort_order=max_order + 1,
    )
    db.add(res)
    log_admin_action(
        db,
        admin.id,
        "ADD_RESOURCE",
        "topic",
        str(topic.id),
        f"Added resource '{res.title}' to topic {topic.topic_code}",
    )
    db.commit()
    db.refresh(res)
    return {
        "id": res.id,
        "title": res.title,
        "resource_format": res.resource_format,
        "url": res.url,
        "resource_kind": res.resource_kind,
    }


@router.delete("/resources/{resource_id}")
def delete_resource(
    resource_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    res = db.query(LearningResource).filter(LearningResource.id == resource_id).first()
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resource not found.")
    log_admin_action(db, admin.id, "DELETE_RESOURCE", "resource", str(res.id), f"Removed resource '{res.title}'")
    db.delete(res)
    db.commit()
    return {"deleted": True}


@router.post("/import-csv")
async def upload_curriculum_csv(
    file: UploadFile = File(...),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    raw = await file.read()
    try:
        csv_text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        csv_text = raw.decode("latin-1")

    try:
        summary = detect_and_import_csv(db, csv_text, filename=file.filename or "uploaded.csv")
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

    log_admin_action(
        db,
        admin.id,
        "IMPORT_CURRICULUM_CSV",
        "track",
        summary.get("track_slug"),
        f"Imported {file.filename}: {summary}",
    )
    db.commit()
    return summary


# ---------- Quiz & Question Bank Management ----------
@router.put("/quizzes/{quiz_id}")
def update_quiz_settings(
    quiz_id: int,
    payload: AdminUpdateQuizRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")

    for field, val in payload.model_dump(exclude_none=True).items():
        setattr(quiz, field, val)

    log_admin_action(
        db,
        admin.id,
        "UPDATE_QUIZ_SETTINGS",
        "quiz",
        str(quiz.id),
        f"Updated settings for quiz {quiz.title}",
    )
    db.commit()
    db.refresh(quiz)
    return {
        "id": quiz.id,
        "title": quiz.title,
        "time_limit_minutes": quiz.time_limit_minutes,
        "passing_percentage": quiz.passing_percentage,
        "max_attempts": quiz.max_attempts,
        "cooldown_minutes": quiz.cooldown_minutes,
        "require_admin_approval": quiz.require_admin_approval,
        "scoring_policy": quiz.scoring_policy,
        "is_active": quiz.is_active,
    }


@router.get("/quizzes/{quiz_id}/questions")
def list_quiz_questions(
    quiz_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")

    questions = (
        db.query(Question)
        .options(joinedload(Question.options))
        .filter(Question.quiz_id == quiz.id)
        .order_by(Question.id.asc())
        .all()
    )
    return [
        {
            "id": q.id,
            "quiz_id": q.quiz_id,
            "topic_id": q.topic_id,
            "question_text": q.question_text,
            "explanation": q.explanation,
            "difficulty_level": q.difficulty_level,
            "is_active": q.is_active,
            "options": [
                {
                    "id": o.id,
                    "option_key": o.option_key,
                    "option_text": o.option_text,
                    "is_correct": o.is_correct,
                }
                for o in sorted(q.options, key=lambda x: x.option_key)
            ],
        }
        for q in questions
    ]


def _validate_question_options(options: list) -> None:
    keys = {o.option_key for o in options}
    if keys != {"A", "B", "C", "D"}:
        raise HTTPException(status_code=400, detail="Options must include exactly keys A, B, C, and D.")
    correct_count = sum(1 for o in options if o.is_correct)
    if correct_count != 1:
        raise HTTPException(status_code=400, detail="Exactly one answer option must be marked as correct.")


@router.post("/quizzes/{quiz_id}/questions", status_code=status.HTTP_201_CREATED)
def create_question(
    quiz_id: int,
    payload: AdminCreateQuestionRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")
    _validate_question_options(payload.options)

    q = Question(
        quiz_id=quiz.id,
        topic_id=quiz.topic_id,
        question_text=payload.question_text.strip(),
        explanation=payload.explanation.strip(),
        difficulty_level=payload.difficulty_level,
        is_active=True,
    )
    db.add(q)
    db.flush()
    for opt in payload.options:
        db.add(
            AnswerOption(
                question_id=q.id,
                option_key=opt.option_key,
                option_text=opt.option_text.strip(),
                is_correct=opt.is_correct,
            )
        )
    log_admin_action(db, admin.id, "CREATE_QUESTION", "quiz", str(quiz.id), f"Added question #{q.id}")
    db.commit()
    return {"id": q.id, "quiz_id": quiz.id}


@router.put("/questions/{question_id}")
def update_question(
    question_id: int,
    payload: AdminUpdateQuestionRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(Question).options(joinedload(Question.options)).filter(Question.id == question_id).first()
    if not q:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found.")

    if payload.question_text is not None:
        q.question_text = payload.question_text.strip()
    if payload.explanation is not None:
        q.explanation = payload.explanation.strip()
    if payload.difficulty_level is not None:
        q.difficulty_level = payload.difficulty_level
    if payload.is_active is not None:
        q.is_active = payload.is_active
    if payload.options is not None:
        _validate_question_options(payload.options)
        for existing_opt in list(q.options):
            db.delete(existing_opt)
        db.flush()
        for opt in payload.options:
            db.add(
                AnswerOption(
                    question_id=q.id,
                    option_key=opt.option_key,
                    option_text=opt.option_text.strip(),
                    is_correct=opt.is_correct,
                )
            )
    log_admin_action(db, admin.id, "UPDATE_QUESTION", "question", str(q.id), f"Updated question #{q.id}")
    db.commit()
    return {"id": q.id, "updated": True}


@router.delete("/questions/{question_id}")
def delete_question(
    question_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(Question).filter(Question.id == question_id).first()
    if not q:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found.")
    log_admin_action(db, admin.id, "DELETE_QUESTION", "question", str(q.id), f"Deleted question #{q.id}")
    db.delete(q)
    db.commit()
    return {"deleted": True}


@router.post("/quizzes/{quiz_id}/questions/import")
def bulk_import_questions(
    quiz_id: int,
    payload: AdminBulkImportQuestionsRequest,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not found.")

    created_count = 0
    for item in payload.questions:
        _validate_question_options(item.options)
        q = Question(
            quiz_id=quiz.id,
            topic_id=quiz.topic_id,
            question_text=item.question_text.strip(),
            explanation=item.explanation.strip(),
            difficulty_level=item.difficulty_level,
            is_active=True,
        )
        db.add(q)
        db.flush()
        for opt in item.options:
            db.add(
                AnswerOption(
                    question_id=q.id,
                    option_key=opt.option_key,
                    option_text=opt.option_text.strip(),
                    is_correct=opt.is_correct,
                )
            )
        created_count += 1

    log_admin_action(
        db,
        admin.id,
        "BULK_IMPORT_QUESTIONS",
        "quiz",
        str(quiz.id),
        f"Imported {created_count} questions into quiz {quiz.title}",
    )
    db.commit()
    return {"imported": created_count}


# ---------- Performance Reports & CSV Export ----------
def _build_performance_rows(db: Session, track_id: Optional[int] = None, search: Optional[str] = None) -> list[dict]:
    trainee_role = db.query(Role).filter(Role.name == "trainee").first()
    users = (
        db.query(User)
        .options(joinedload(User.track_assignments).joinedload(TrackAssignment.track))
        .filter(User.role_id == trainee_role.id)
        .order_by(User.full_name.asc())
        .all()
        if trainee_role
        else []
    )
    tracks = (
        db.query(TrainingTrack)
        .options(joinedload(TrainingTrack.modules).joinedload(Module.topics).joinedload(Topic.quiz))
        .all()
    )
    tracks_by_id = {t.id: t for t in tracks}

    all_progress = db.query(TopicProgress).all()
    prog_by_user: dict[int, dict[int, TopicProgress]] = {}
    for tp in all_progress:
        prog_by_user.setdefault(tp.user_id, {})[tp.topic_id] = tp

    all_attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.status.in_(["submitted", "expired"]))
        .order_by(QuizAttempt.submitted_at.asc())
        .all()
    )
    attempts_by_user: dict[int, list[QuizAttempt]] = {}
    for att in all_attempts:
        attempts_by_user.setdefault(att.user_id, []).append(att)

    rows = []
    for u in users:
        if search:
            s = search.lower()
            if s not in u.full_name.lower() and s not in u.email.lower():
                continue

        user_assignments = [ta for ta in u.track_assignments if (track_id is None or ta.track_id == track_id)]
        if not user_assignments and track_id is None:
            rows.append(
                {
                    "user_id": u.id,
                    "name": u.full_name,
                    "email": u.email,
                    "is_active": u.is_active,
                    "track_id": None,
                    "assigned_track": "Unassigned",
                    "modules_completed": 0,
                    "total_modules": 0,
                    "module_progress": "0/0",
                    "topics_completed": 0,
                    "total_topics": 0,
                    "topic_completion": "0/0 (0%)",
                    "actual_reading_minutes": 0.0,
                    "estimated_reading_minutes": 0,
                    "quiz_attempts": 0,
                    "latest_score": None,
                    "best_score": None,
                    "quizzes_passed": 0,
                    "pass_fail_status": "Not Started",
                    "last_activity": u.last_login_at,
                }
            )
            continue

        u_prog = prog_by_user.get(u.id, {})
        u_attempts = attempts_by_user.get(u.id, [])

        for ta in user_assignments:
            track = tracks_by_id.get(ta.track_id)
            if not track:
                continue
            track_topic_ids = set()
            total_modules = len(track.modules)
            modules_completed = 0
            total_topics = 0
            topics_completed = 0
            actual_seconds = 0
            est_minutes = 0
            last_act = u.last_login_at
            track_quiz_ids = set()

            for mod in track.modules:
                mod_done = 0
                for t in mod.topics:
                    total_topics += 1
                    track_topic_ids.add(t.id)
                    est_minutes += t.estimated_reading_minutes
                    if t.quiz:
                        track_quiz_ids.add(t.quiz.id)
                    tp = u_prog.get(t.id)
                    if tp:
                        actual_seconds += tp.total_active_seconds
                        if tp.is_completed:
                            topics_completed += 1
                            mod_done += 1
                        if tp.last_opened_at and (last_act is None or tp.last_opened_at > last_act):
                            last_act = tp.last_opened_at
                if mod.topics and mod_done == len(mod.topics):
                    modules_completed += 1

            t_attempts = [a for a in u_attempts if a.quiz_id in track_quiz_ids]
            for a in t_attempts:
                if a.submitted_at and (last_act is None or a.submitted_at > last_act):
                    last_act = a.submitted_at

            latest_score = t_attempts[-1].score_percentage if t_attempts else None
            best_score = max((a.score_percentage for a in t_attempts), default=None)

            # Count distinct quizzes effectively passed
            by_q: dict[int, list[QuizAttempt]] = {}
            for a in t_attempts:
                by_q.setdefault(a.quiz_id, []).append(a)
            quizzes_passed = 0
            quizzes_failed = 0
            for mod in track.modules:
                for t in mod.topics:
                    if t.quiz and t.quiz.id in by_q:
                        eff = compute_effective_quiz_status(t.quiz, by_q[t.quiz.id])
                        if eff["passed"]:
                            quizzes_passed += 1
                        else:
                            quizzes_failed += 1

            if total_topics > 0 and quizzes_passed == total_topics:
                pf_status = "PASS"
            elif quizzes_failed > 0:
                pf_status = "FAIL"
            elif quizzes_passed > 0:
                pf_status = "IN PROGRESS"
            else:
                pf_status = "NOT STARTED"

            pct = round((topics_completed / total_topics) * 100, 1) if total_topics else 0.0
            rows.append(
                {
                    "user_id": u.id,
                    "name": u.full_name,
                    "email": u.email,
                    "is_active": u.is_active,
                    "track_id": track.id,
                    "assigned_track": track.title,
                    "modules_completed": modules_completed,
                    "total_modules": total_modules,
                    "module_progress": f"{modules_completed}/{total_modules}",
                    "topics_completed": topics_completed,
                    "total_topics": total_topics,
                    "topic_completion": f"{topics_completed}/{total_topics} ({pct}%)",
                    "actual_reading_minutes": round(actual_seconds / 60, 1),
                    "estimated_reading_minutes": est_minutes,
                    "quiz_attempts": len(t_attempts),
                    "latest_score": latest_score,
                    "best_score": best_score,
                    "quizzes_passed": quizzes_passed,
                    "pass_fail_status": pf_status,
                    "last_activity": last_act,
                }
            )
    return rows


@router.get("/reports/performance")
def performance_report(
    track_id: Optional[int] = Query(default=None),
    search: Optional[str] = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return _build_performance_rows(db, track_id=track_id, search=search)


@router.get("/reports/performance/export")
def export_performance_csv(
    track_id: Optional[int] = Query(default=None),
    search: Optional[str] = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    data = _build_performance_rows(db, track_id=track_id, search=search)
    headers = [
        "Name",
        "Email",
        "Assigned Track",
        "Module Progress",
        "Topic Completion",
        "Actual Reading Time (min)",
        "Estimated Reading Time (min)",
        "Quiz Attempts",
        "Quizzes Passed",
        "Latest Score (%)",
        "Best Score (%)",
        "Pass/Fail Status",
        "Last Activity (UTC)",
    ]
    csv_rows = [
        [
            r["name"],
            r["email"],
            r["assigned_track"],
            r["module_progress"],
            r["topic_completion"],
            r["actual_reading_minutes"],
            r["estimated_reading_minutes"],
            r["quiz_attempts"],
            r["quizzes_passed"],
            r["latest_score"] if r["latest_score"] is not None else "",
            r["best_score"] if r["best_score"] is not None else "",
            r["pass_fail_status"],
            r["last_activity"].isoformat() if r["last_activity"] else "",
        ]
        for r in data
    ]
    return _csv_response("sap_training_performance_report.csv", headers, csv_rows)


# ---------- Activity Monitoring & CSV Export ----------
def _query_activity_logs(
    db: Session,
    search: Optional[str] = None,
    event_type: Optional[str] = None,
    severity: Optional[str] = None,
    category: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    limit: int = 500,
) -> list[dict]:
    q = db.query(ActivityLog).options(joinedload(ActivityLog.user)).order_by(ActivityLog.created_at.desc())
    if event_type:
        q = q.filter(ActivityLog.event_type == event_type)
    if severity:
        q = q.filter(ActivityLog.severity == severity)
    if category:
        q = q.filter(ActivityLog.category == category)
    if date_from:
        try:
            dt_from = datetime.fromisoformat(date_from)
            q = q.filter(ActivityLog.created_at >= dt_from)
        except ValueError:
            pass
    if date_to:
        try:
            dt_to = datetime.fromisoformat(date_to)
            q = q.filter(ActivityLog.created_at <= dt_to)
        except ValueError:
            pass

    logs = q.limit(limit).all()
    tracks_map = {t.id: t.title for t in db.query(TrainingTrack.id, TrainingTrack.title).all()}
    modules_map = {m.id: m.title for m in db.query(Module.id, Module.title).all()}
    topics_map = {t.id: f"{t.topic_code} - {t.title}" for t in db.query(Topic.id, Topic.topic_code, Topic.title).all()}

    out = []
    for al in logs:
        u_name = al.user.full_name if al.user else "Unknown"
        u_email = al.user.email if al.user else ""
        if search:
            s = search.lower()
            if (
                s not in u_name.lower()
                and s not in u_email.lower()
                and s not in al.event_type.lower()
                and s not in (al.details or "").lower()
            ):
                continue
        out.append(
            {
                "id": al.id,
                "user_id": al.user_id,
                "user_name": u_name,
                "user_email": u_email,
                "track_id": al.track_id,
                "track_title": tracks_map.get(al.track_id),
                "module_id": al.module_id,
                "module_title": modules_map.get(al.module_id),
                "topic_id": al.topic_id,
                "topic_label": topics_map.get(al.topic_id),
                "quiz_id": al.quiz_id,
                "attempt_id": al.attempt_id,
                "event_type": al.event_type,
                "category": al.category,
                "severity": al.severity,
                "details": al.details,
                "created_at": al.created_at,
            }
        )
    return out


@router.get("/activity-logs")
def get_activity_logs(
    search: Optional[str] = Query(default=None),
    event_type: Optional[str] = Query(default=None),
    severity: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    date_from: Optional[str] = Query(default=None),
    date_to: Optional[str] = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return _query_activity_logs(
        db,
        search=search,
        event_type=event_type,
        severity=severity,
        category=category,
        date_from=date_from,
        date_to=date_to,
    )


@router.get("/activity-logs/export")
def export_activity_logs_csv(
    search: Optional[str] = Query(default=None),
    event_type: Optional[str] = Query(default=None),
    severity: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    date_from: Optional[str] = Query(default=None),
    date_to: Optional[str] = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    rows = _query_activity_logs(
        db,
        search=search,
        event_type=event_type,
        severity=severity,
        category=category,
        date_from=date_from,
        date_to=date_to,
        limit=5000,
    )
    headers = [
        "Timestamp (UTC)",
        "User ID",
        "User Name",
        "User Email",
        "Track",
        "Module",
        "Topic",
        "Quiz ID",
        "Event Type",
        "Classification",
        "Severity",
        "Details",
    ]
    csv_rows = [
        [
            r["created_at"].isoformat() if r["created_at"] else "",
            r["user_id"],
            r["user_name"],
            r["user_email"],
            r["track_title"] or "",
            r["module_title"] or "",
            r["topic_label"] or "",
            r["quiz_id"] or "",
            r["event_type"],
            r["category"],
            r["severity"],
            r["details"] or "",
        ]
        for r in rows
    ]
    return _csv_response("sap_training_activity_logs.csv", headers, csv_rows)


@router.get("/audit-logs")
def get_admin_audit_logs(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    logs = db.query(AdminAuditLog).order_by(AdminAuditLog.created_at.desc()).limit(200).all()
    users_map = {u.id: u.email for u in db.query(User.id, User.email).all()}
    return [
        {
            "id": l.id,
            "admin_email": users_map.get(l.admin_user_id, "system"),
            "action": l.action,
            "target_type": l.target_type,
            "target_id": l.target_id,
            "details": l.details,
            "created_at": l.created_at,
        }
        for l in logs
    ]
