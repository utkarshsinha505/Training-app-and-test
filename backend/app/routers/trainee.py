from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import (
    Module,
    Quiz,
    QuizAttempt,
    ReadingSession,
    Topic,
    TopicProgress,
    TrackAssignment,
    TrainingTrack,
    User,
)
from app.schemas import ReadingCloseRequest, ReadingHeartbeatRequest, ReadingStartResponse
from app.security import get_current_user
from app.services.audience_helper import classify_topic_audience, get_track_audience_meta
from app.services.quiz_service import (
    assert_user_track_access,
    compute_effective_quiz_status,
    ensure_utc,
    evaluate_retake_eligibility,
)

router = APIRouter(prefix="/api/trainee", tags=["Trainee"])


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _get_or_create_progress(db: Session, user_id: int, topic_id: int) -> TopicProgress:
    prog = (
        db.query(TopicProgress)
        .filter(TopicProgress.user_id == user_id, TopicProgress.topic_id == topic_id)
        .first()
    )
    if not prog:
        prog = TopicProgress(user_id=user_id, topic_id=topic_id, visit_count=0, total_active_seconds=0)
        db.add(prog)
        db.flush()
    return prog


@router.get("/dashboard")
def trainee_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role and current_user.role.name == "admin":
        tracks = (
            db.query(TrainingTrack)
            .options(joinedload(TrainingTrack.modules).joinedload(Module.topics).joinedload(Topic.quiz))
            .order_by(TrainingTrack.sort_order.asc())
            .all()
        )
    else:
        assigned_ids = [
            ta.track_id
            for ta in db.query(TrackAssignment).filter(TrackAssignment.user_id == current_user.id).all()
        ]
        if not assigned_ids:
            return {"user": {"id": current_user.id, "full_name": current_user.full_name, "email": current_user.email}, "tracks": []}
        tracks = (
            db.query(TrainingTrack)
            .options(joinedload(TrainingTrack.modules).joinedload(Module.topics).joinedload(Topic.quiz))
            .filter(TrainingTrack.id.in_(assigned_ids))
            .order_by(TrainingTrack.sort_order.asc())
            .all()
        )

    progress_map = {
        tp.topic_id: tp
        for tp in db.query(TopicProgress).filter(TopicProgress.user_id == current_user.id).all()
    }
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id, QuizAttempt.status.in_(["submitted", "expired"]))
        .all()
    )
    attempts_by_quiz: dict[int, list[QuizAttempt]] = {}
    for att in attempts:
        attempts_by_quiz.setdefault(att.quiz_id, []).append(att)

    track_cards = []
    for track in tracks:
        modules = sorted(track.modules, key=lambda m: m.sort_order)
        total_modules = len(modules)
        modules_completed = 0
        total_topics = 0
        topics_completed = 0
        quizzes_passed = 0
        quizzes_failed = 0
        total_active_seconds = 0
        total_estimated_minutes = 0

        for mod in modules:
            mod_topics = sorted(mod.topics, key=lambda t: t.sort_order)
            total_topics += len(mod_topics)
            mod_done = 0
            for t in mod_topics:
                total_estimated_minutes += t.estimated_reading_minutes
                prog = progress_map.get(t.id)
                if prog:
                    total_active_seconds += prog.total_active_seconds
                    if prog.is_completed:
                        topics_completed += 1
                        mod_done += 1
                if t.quiz:
                    q_status = compute_effective_quiz_status(t.quiz, attempts_by_quiz.get(t.quiz.id, []))
                    if q_status["status"] == "PASS":
                        quizzes_passed += 1
                    elif q_status["status"] == "FAIL":
                        quizzes_failed += 1
            if mod_topics and mod_done == len(mod_topics):
                modules_completed += 1

        topics_pending = total_topics - topics_completed
        completion_pct = round((topics_completed / total_topics) * 100, 1) if total_topics else 0.0

        if total_topics > 0 and quizzes_passed == total_topics:
            assessment_status = "All Passed"
        elif quizzes_passed > 0 or quizzes_failed > 0:
            assessment_status = f"{quizzes_passed}/{total_topics} Passed" + (
                f" ({quizzes_failed} Failed)" if quizzes_failed else ""
            )
        else:
            assessment_status = "Not Started"

        aud_meta = get_track_audience_meta(track.slug)

        track_cards.append(
            {
                "id": track.id,
                "slug": track.slug,
                "code": track.code,
                "title": track.title,
                "subtitle": track.subtitle,
                "description": track.description,
                "audience_label": aud_meta["audience_label"],
                "primary_focus": aud_meta["primary_focus"],
                "focus_description": aud_meta["focus_description"],
                "total_modules": total_modules,
                "modules_completed": modules_completed,
                "total_topics": total_topics,
                "topics_completed": topics_completed,
                "topics_pending": topics_pending,
                "completion_percentage": completion_pct,
                "quizzes_passed": quizzes_passed,
                "quizzes_failed": quizzes_failed,
                "overall_assessment_status": assessment_status,
                "total_active_reading_seconds": total_active_seconds,
                "total_estimated_reading_minutes": total_estimated_minutes,
            }
        )

    return {
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email,
        },
        "tracks": track_cards,
    }


@router.get("/tracks/{track_id}")
def get_trainee_track(
    track_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    track = (
        db.query(TrainingTrack)
        .options(
            joinedload(TrainingTrack.modules)
            .joinedload(Module.topics)
            .joinedload(Topic.quiz),
            joinedload(TrainingTrack.modules)
            .joinedload(Module.topics)
            .joinedload(Topic.resources),
        )
        .filter(TrainingTrack.id == track_id)
        .first()
    )
    if not track:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training track not found.")

    assert_user_track_access(db, current_user, track.id)

    progress_map = {
        tp.topic_id: tp
        for tp in db.query(TopicProgress).filter(TopicProgress.user_id == current_user.id).all()
    }
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id, QuizAttempt.status.in_(["submitted", "expired"]))
        .all()
    )
    attempts_by_quiz: dict[int, list[QuizAttempt]] = {}
    for att in attempts:
        attempts_by_quiz.setdefault(att.quiz_id, []).append(att)

    modules_out = []
    total_topics = 0
    total_completed = 0
    total_passed = 0

    for mod in sorted(track.modules, key=lambda m: m.sort_order):
        topics_list = sorted(mod.topics, key=lambda t: t.sort_order)
        mod_completed = 0
        mod_passed = 0
        topics_out = []

        for t in topics_list:
            total_topics += 1
            prog = progress_map.get(t.id)
            is_completed = bool(prog and prog.is_completed)
            if is_completed:
                mod_completed += 1
                total_completed += 1

            q_info = (
                compute_effective_quiz_status(t.quiz, attempts_by_quiz.get(t.quiz.id, []))
                if t.quiz
                else {"status": "not_attempted", "effective_score_percentage": None, "passed": False}
            )
            if q_info["passed"]:
                mod_passed += 1
                total_passed += 1

            topics_out.append(
                {
                    "id": t.id,
                    "topic_code": t.topic_code,
                    "sort_order": t.sort_order,
                    "title": t.title,
                    "short_description": t.short_description,
                    "target_audience": t.target_audience,
                    "audience_category": classify_topic_audience(t.target_audience, track.slug),
                    "difficulty_level": t.difficulty_level,
                    "priority": t.priority,
                    "estimated_reading_minutes": t.estimated_reading_minutes,
                    "has_learning_content": t.has_learning_content,
                    "resource_count": len(t.resources),
                    "is_completed": is_completed,
                    "completed_at": prog.completed_at if prog else None,
                    "actual_reading_seconds": prog.total_active_seconds if prog else 0,
                    "quiz_id": t.quiz.id if t.quiz else None,
                    "quiz_status": q_info["status"],
                    "quiz_score_percentage": q_info["effective_score_percentage"],
                }
            )

        mod_pct = round((mod_completed / len(topics_list)) * 100, 1) if topics_list else 0.0
        modules_out.append(
            {
                "id": mod.id,
                "module_number": mod.module_number,
                "title": mod.title,
                "description": mod.description,
                "sort_order": mod.sort_order,
                "total_topics": len(topics_list),
                "completed_topics": mod_completed,
                "passed_quizzes": mod_passed,
                "completion_percentage": mod_pct,
                "topics": topics_out,
            }
        )

    aud_meta = get_track_audience_meta(track.slug)

    return {
        "id": track.id,
        "slug": track.slug,
        "code": track.code,
        "title": track.title,
        "subtitle": track.subtitle,
        "description": track.description,
        "audience_label": aud_meta["audience_label"],
        "primary_focus": aud_meta["primary_focus"],
        "focus_description": aud_meta["focus_description"],
        "total_modules": len(modules_out),
        "total_topics": total_topics,
        "topics_completed": total_completed,
        "topics_pending": total_topics - total_completed,
        "quizzes_passed": total_passed,
        "completion_percentage": round((total_completed / total_topics) * 100, 1) if total_topics else 0.0,
        "modules": modules_out,
    }


@router.get("/modules/{module_id}")
def get_trainee_module(
    module_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    mod = (
        db.query(Module)
        .options(
            joinedload(Module.track),
            joinedload(Module.topics).joinedload(Topic.resources),
            joinedload(Module.topics).joinedload(Topic.quiz),
        )
        .filter(Module.id == module_id)
        .first()
    )
    if not mod:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Module not found.")

    assert_user_track_access(db, current_user, mod.track_id)

    progress_map = {
        tp.topic_id: tp
        for tp in db.query(TopicProgress).filter(TopicProgress.user_id == current_user.id).all()
    }
    attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == current_user.id, QuizAttempt.status.in_(["submitted", "expired"]))
        .all()
    )
    attempts_by_quiz: dict[int, list[QuizAttempt]] = {}
    for att in attempts:
        attempts_by_quiz.setdefault(att.quiz_id, []).append(att)

    topics_out = []
    completed_count = 0
    for t in sorted(mod.topics, key=lambda x: x.sort_order):
        prog = progress_map.get(t.id)
        is_completed = bool(prog and prog.is_completed)
        if is_completed:
            completed_count += 1
        q_info = (
            compute_effective_quiz_status(t.quiz, attempts_by_quiz.get(t.quiz.id, []))
            if t.quiz
            else {"status": "not_attempted", "effective_score_percentage": None, "passed": False}
        )
        topics_out.append(
            {
                "id": t.id,
                "topic_code": t.topic_code,
                "sort_order": t.sort_order,
                "title": t.title,
                "short_description": t.short_description,
                "target_audience": t.target_audience,
                "audience_category": classify_topic_audience(t.target_audience, mod.track.slug),
                "difficulty_level": t.difficulty_level,
                "priority": t.priority,
                "estimated_reading_minutes": t.estimated_reading_minutes,
                "has_learning_content": t.has_learning_content,
                "is_completed": is_completed,
                "actual_reading_seconds": prog.total_active_seconds if prog else 0,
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
                "quiz_id": t.quiz.id if t.quiz else None,
                "quiz_status": q_info["status"],
                "quiz_score_percentage": q_info["effective_score_percentage"],
            }
        )

    return {
        "id": mod.id,
        "track_id": mod.track_id,
        "track_title": mod.track.title,
        "module_number": mod.module_number,
        "title": mod.title,
        "description": mod.description,
        "total_topics": len(topics_out),
        "completed_topics": completed_count,
        "topics": topics_out,
    }


@router.get("/topics/{topic_id}")
def get_trainee_topic(
    topic_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    topic = (
        db.query(Topic)
        .options(
            joinedload(Topic.track),
            joinedload(Topic.module),
            joinedload(Topic.resources),
            joinedload(Topic.quiz),
        )
        .filter(Topic.id == topic_id)
        .first()
    )
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")

    assert_user_track_access(db, current_user, topic.track_id)

    # Previous and next topic within the same track in exact curriculum order
    track_topics = (
        db.query(Topic.id, Topic.topic_code, Topic.title)
        .filter(Topic.track_id == topic.track_id)
        .order_by(Topic.sort_order.asc())
        .all()
    )
    prev_topic = None
    next_topic = None
    for idx, row in enumerate(track_topics):
        if row.id == topic.id:
            if idx > 0:
                p = track_topics[idx - 1]
                prev_topic = {"id": p.id, "topic_code": p.topic_code, "title": p.title}
            if idx + 1 < len(track_topics):
                n = track_topics[idx + 1]
                next_topic = {"id": n.id, "topic_code": n.topic_code, "title": n.title}
            break

    prog = (
        db.query(TopicProgress)
        .filter(TopicProgress.user_id == current_user.id, TopicProgress.topic_id == topic.id)
        .first()
    )

    quiz_summary = None
    if topic.quiz:
        elig = evaluate_retake_eligibility(db, current_user, topic, topic.quiz)
        eff = compute_effective_quiz_status(topic.quiz, elig["completed_attempts"])
        quiz_summary = {
            "quiz_id": topic.quiz.id,
            "title": topic.quiz.title,
            "time_limit_minutes": topic.quiz.time_limit_minutes,
            "questions_per_attempt": topic.quiz.questions_per_attempt,
            "marks_per_question": topic.quiz.marks_per_question,
            "passing_percentage": topic.quiz.passing_percentage,
            "max_attempts": topic.quiz.max_attempts,
            "cooldown_minutes": topic.quiz.cooldown_minutes,
            "require_admin_approval": topic.quiz.require_admin_approval,
            "scoring_policy": topic.quiz.scoring_policy,
            "can_start": elig["can_start"],
            "can_resume": elig["can_resume"],
            "active_attempt_id": elig["active_attempt_id"],
            "blocked_reason": elig["reason"],
            "attempts_used": elig["attempts_used"],
            "effective_status": eff["status"],
            "effective_score_percentage": eff["effective_score_percentage"],
            "best_score_percentage": eff["best_score_percentage"],
            "latest_score_percentage": eff["latest_score_percentage"],
            "passed": eff["passed"],
            "attempt_history": [
                {
                    "attempt_id": a.id,
                    "attempt_number": a.attempt_number,
                    "status": a.status,
                    "result_label": "PASS" if a.passed else "FAIL",
                    "score_marks": a.score_marks,
                    "max_marks": a.max_marks,
                    "score_percentage": a.score_percentage,
                    "time_taken_seconds": a.time_taken_seconds,
                    "submitted_at": a.submitted_at,
                    "auto_submitted": a.auto_submitted,
                }
                for a in elig["completed_attempts"]
            ],
        }

    return {
        "id": topic.id,
        "track_id": topic.track_id,
        "track_title": topic.track.title,
        "module_id": topic.module_id,
        "module_number": topic.module.module_number,
        "module_title": topic.module.title,
        "topic_code": topic.topic_code,
        "sort_order": topic.sort_order,
        "title": topic.title,
        "short_description": topic.short_description,
        "learning_objectives": topic.learning_objectives,
        "target_audience": topic.target_audience,
        "audience_category": classify_topic_audience(topic.target_audience, topic.track.slug),
        "difficulty_level": topic.difficulty_level,
        "priority": topic.priority,
        "business_relevance": topic.business_relevance,
        "certification_reference": topic.certification_reference,
        "curriculum_notes": topic.curriculum_notes,
        "sharepoint_doc_ref": topic.sharepoint_doc_ref,
        "has_learning_content": topic.has_learning_content,
        "learning_content": topic.learning_content,
        "empty_content_message": None if topic.has_learning_content else "Learning content will be available soon.",
        "computed_word_count": topic.computed_word_count,
        "estimated_reading_minutes": topic.estimated_reading_minutes,
        "resources": [
            {
                "id": r.id,
                "title": r.title,
                "resource_format": r.resource_format,
                "url": r.url,
                "resource_kind": r.resource_kind,
            }
            for r in sorted(topic.resources, key=lambda x: x.sort_order)
        ],
        "progress": {
            "is_completed": bool(prog and prog.is_completed),
            "completed_at": prog.completed_at if prog else None,
            "visit_count": prog.visit_count if prog else 0,
            "total_active_seconds": prog.total_active_seconds if prog else 0,
            "first_opened_at": prog.first_opened_at if prog else None,
            "last_opened_at": prog.last_opened_at if prog else None,
        },
        "previous_topic": prev_topic,
        "next_topic": next_topic,
        "quiz": quiz_summary,
    }


@router.post("/topics/{topic_id}/reading/start", response_model=ReadingStartResponse)
def start_reading_session(
    topic_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")
    assert_user_track_access(db, current_user, topic.track_id)

    now = utcnow()
    # Close any stale open sessions for this user+topic
    open_sessions = (
        db.query(ReadingSession)
        .filter(
            ReadingSession.user_id == current_user.id,
            ReadingSession.topic_id == topic.id,
            ReadingSession.is_active == True,  # noqa: E712
        )
        .all()
    )
    for sess in open_sessions:
        sess.is_active = False
        sess.closed_at = sess.last_heartbeat_at

    session = ReadingSession(
        user_id=current_user.id,
        topic_id=topic.id,
        opened_at=now,
        last_heartbeat_at=now,
        active_seconds=0,
        is_active=True,
    )
    db.add(session)

    prog = _get_or_create_progress(db, current_user.id, topic.id)
    if not prog.first_opened_at:
        prog.first_opened_at = now
    prog.last_opened_at = now
    prog.visit_count += 1

    db.commit()
    db.refresh(session)
    db.refresh(prog)

    return ReadingStartResponse(
        session_id=session.id,
        topic_id=topic.id,
        opened_at=ensure_utc(session.opened_at),
        visit_count=prog.visit_count,
        total_active_seconds=prog.total_active_seconds,
    )


@router.post("/topics/{topic_id}/reading/heartbeat")
def reading_heartbeat(
    topic_id: int,
    payload: ReadingHeartbeatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = (
        db.query(ReadingSession)
        .filter(
            ReadingSession.id == payload.session_id,
            ReadingSession.user_id == current_user.id,
            ReadingSession.topic_id == topic_id,
        )
        .first()
    )
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reading session not found.")

    now = utcnow()
    last_hb = ensure_utc(session.last_heartbeat_at)
    server_elapsed = max(0, int((now - last_hb).total_seconds()))

    # Do not count prolonged inactivity or background tabs; cap per-heartbeat delta server-side
    credited = 0
    if payload.is_visible and payload.is_active_interaction and session.is_active:
        credited = min(payload.delta_seconds, server_elapsed + 2, 30)
        if credited > 0:
            session.active_seconds += credited
            prog = _get_or_create_progress(db, current_user.id, topic_id)
            prog.total_active_seconds += credited
            prog.last_opened_at = now

    session.last_heartbeat_at = now
    db.commit()

    prog = _get_or_create_progress(db, current_user.id, topic_id)
    return {
        "session_id": session.id,
        "credited_seconds": credited,
        "session_active_seconds": session.active_seconds,
        "total_active_seconds": prog.total_active_seconds,
    }


@router.post("/topics/{topic_id}/reading/close")
def close_reading_session(
    topic_id: int,
    payload: ReadingCloseRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = (
        db.query(ReadingSession)
        .filter(
            ReadingSession.id == payload.session_id,
            ReadingSession.user_id == current_user.id,
            ReadingSession.topic_id == topic_id,
        )
        .first()
    )
    if not session:
        return {"closed": False}

    now = utcnow()
    if session.is_active and payload.final_delta_seconds > 0:
        server_elapsed = max(0, int((now - ensure_utc(session.last_heartbeat_at)).total_seconds()))
        credited = min(payload.final_delta_seconds, server_elapsed + 2, 30)
        if credited > 0:
            session.active_seconds += credited
            prog = _get_or_create_progress(db, current_user.id, topic_id)
            prog.total_active_seconds += credited

    session.is_active = False
    session.closed_at = now
    session.last_heartbeat_at = now
    db.commit()
    return {"closed": True, "session_active_seconds": session.active_seconds}


@router.post("/topics/{topic_id}/complete")
def mark_topic_completed(
    topic_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")
    assert_user_track_access(db, current_user, topic.track_id)

    now = utcnow()
    prog = _get_or_create_progress(db, current_user.id, topic.id)
    if not prog.first_opened_at:
        prog.first_opened_at = now
    prog.last_opened_at = now
    if not prog.is_completed:
        prog.is_completed = True
        prog.completed_at = now
    db.commit()
    db.refresh(prog)

    return {
        "topic_id": topic.id,
        "is_completed": prog.is_completed,
        "completed_at": prog.completed_at,
        "assessment_unlocked": True,
    }
