import json
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AnswerOption, Quiz, QuizAttempt, SubmittedAnswer, Topic, User
from app.schemas import SaveAnswersRequest, SubmitQuizRequest
from app.security import get_current_user
from app.services.quiz_service import (
    assert_user_track_access,
    compute_effective_quiz_status,
    ensure_utc,
    evaluate_retake_eligibility,
    finalize_attempt,
    serialize_attempt_for_taking,
    serialize_attempt_result,
    start_or_resume_attempt,
)

router = APIRouter(prefix="/api/quizzes", tags=["Quizzes"])


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _persist_answers(db: Session, attempt: QuizAttempt, items: list) -> None:
    valid_qids = set(json.loads(attempt.question_ids_json))
    now = utcnow()
    for item in items:
        if item.question_id not in valid_qids:
            continue
        if item.selected_option_id is not None:
            opt = (
                db.query(AnswerOption)
                .filter(
                    AnswerOption.id == item.selected_option_id,
                    AnswerOption.question_id == item.question_id,
                )
                .first()
            )
            if not opt:
                continue
        sa = (
            db.query(SubmittedAnswer)
            .filter(
                SubmittedAnswer.attempt_id == attempt.id,
                SubmittedAnswer.question_id == item.question_id,
            )
            .first()
        )
        if sa:
            sa.selected_option_id = item.selected_option_id
            sa.answered_at = now
        else:
            db.add(
                SubmittedAnswer(
                    attempt_id=attempt.id,
                    question_id=item.question_id,
                    selected_option_id=item.selected_option_id,
                    answered_at=now,
                )
            )
    db.commit()


@router.get("/topics/{topic_id}/status")
def get_quiz_status(
    topic_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")
    assert_user_track_access(db, current_user, topic.track_id)

    quiz = db.query(Quiz).filter(Quiz.topic_id == topic.id).first()
    if not quiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz not configured for this topic.")

    elig = evaluate_retake_eligibility(db, current_user, topic, quiz)
    eff = compute_effective_quiz_status(quiz, elig["completed_attempts"])
    return {
        "quiz_id": quiz.id,
        "topic_id": topic.id,
        "track_id": topic.track_id,
        "module_id": topic.module_id,
        "topic_code": topic.topic_code,
        "topic_title": topic.title,
        "title": quiz.title,
        "time_limit_minutes": quiz.time_limit_minutes,
        "questions_per_attempt": quiz.questions_per_attempt,
        "marks_per_question": quiz.marks_per_question,
        "passing_percentage": quiz.passing_percentage,
        "max_attempts": quiz.max_attempts,
        "cooldown_minutes": quiz.cooldown_minutes,
        "require_admin_approval": quiz.require_admin_approval,
        "scoring_policy": quiz.scoring_policy,
        "topic_completed": elig["topic_completed"],
        "can_start": elig["can_start"],
        "can_resume": elig["can_resume"],
        "active_attempt_id": elig["active_attempt_id"],
        "blocked_reason": elig["reason"],
        "attempts_used": elig["attempts_used"],
        "cooldown_remaining_seconds": elig["cooldown_remaining_seconds"],
        "effective_status": eff["status"],
        "effective_score_percentage": eff["effective_score_percentage"],
        "best_score_percentage": eff["best_score_percentage"],
        "latest_score_percentage": eff["latest_score_percentage"],
        "passed": eff["passed"],
        "attempts": [
            {
                "attempt_id": a.id,
                "attempt_number": a.attempt_number,
                "status": a.status,
                "result_label": "PASS" if a.passed else "FAIL",
                "passed": bool(a.passed),
                "score_marks": a.score_marks,
                "max_marks": a.max_marks,
                "score_percentage": a.score_percentage,
                "time_taken_seconds": a.time_taken_seconds,
                "started_at": ensure_utc(a.started_at),
                "submitted_at": ensure_utc(a.submitted_at) if a.submitted_at else None,
                "auto_submitted": a.auto_submitted,
            }
            for a in elig["completed_attempts"]
        ],
    }


@router.post("/topics/{topic_id}/start")
def start_quiz_attempt(
    topic_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    topic = db.query(Topic).filter(Topic.id == topic_id).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found.")
    assert_user_track_access(db, current_user, topic.track_id)

    quiz = db.query(Quiz).filter(Quiz.topic_id == topic.id).first()
    if not quiz or not quiz.is_active:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Active quiz not found.")

    attempt, resumed = start_or_resume_attempt(db, current_user, topic, quiz)
    return serialize_attempt_for_taking(db, attempt, resumed=resumed)


@router.put("/attempts/{attempt_id}/answers")
def save_attempt_answers(
    attempt_id: int,
    payload: SaveAnswersRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    attempt = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.id == attempt_id, QuizAttempt.user_id == current_user.id)
        .first()
    )
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz attempt not found.")
    if attempt.status != "in_progress":
        return {"saved": False, "status": attempt.status, "expired": attempt.status == "expired"}

    now = utcnow()
    if now >= ensure_utc(attempt.deadline_at):
        finalize_attempt(db, attempt, auto_submitted=True)
        return {
            "saved": False,
            "status": "expired",
            "expired": True,
            "result": serialize_attempt_result(db, attempt),
        }

    _persist_answers(db, attempt, payload.answers)
    remaining = max(0, int((ensure_utc(attempt.deadline_at) - utcnow()).total_seconds()))
    return {
        "saved": True,
        "status": "in_progress",
        "expired": False,
        "remaining_seconds": remaining,
        "server_time": utcnow(),
    }


@router.post("/attempts/{attempt_id}/submit")
def submit_quiz_attempt(
    attempt_id: int,
    payload: SubmitQuizRequest = SubmitQuizRequest(),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    attempt = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.id == attempt_id, QuizAttempt.user_id == current_user.id)
        .first()
    )
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz attempt not found.")

    if attempt.status != "in_progress":
        return serialize_attempt_result(db, attempt)

    now = utcnow()
    is_expired = now >= ensure_utc(attempt.deadline_at)

    # Accept final answer payload only if submitted before deadline (with a small 5s network grace)
    if payload.answers and (now - ensure_utc(attempt.deadline_at)).total_seconds() <= 5:
        _persist_answers(db, attempt, payload.answers)

    finalize_attempt(db, attempt, auto_submitted=is_expired)
    return serialize_attempt_result(db, attempt)


@router.get("/attempts/{attempt_id}/result")
def get_attempt_result(
    attempt_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    attempt = db.query(QuizAttempt).filter(QuizAttempt.id == attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quiz attempt not found.")

    is_admin = bool(current_user.role and current_user.role.name == "admin")
    if not is_admin and attempt.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied.")

    if attempt.status == "in_progress" and utcnow() >= ensure_utc(attempt.deadline_at):
        finalize_attempt(db, attempt, auto_submitted=True)

    return serialize_attempt_result(db, attempt)
