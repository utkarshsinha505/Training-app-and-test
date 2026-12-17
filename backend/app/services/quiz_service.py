import json
import random
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.models import (
    AnswerOption,
    Question,
    Quiz,
    QuizAttempt,
    RetakeApproval,
    SubmittedAnswer,
    Topic,
    TopicProgress,
    TrackAssignment,
    User,
)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def ensure_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def assert_user_track_access(db: Session, user: User, track_id: int) -> None:
    if user.role and user.role.name == "admin":
        return
    assigned = (
        db.query(TrackAssignment)
        .filter(TrackAssignment.user_id == user.id, TrackAssignment.track_id == track_id)
        .first()
    )
    if not assigned:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have access to this training track.",
        )


def finalize_attempt(db: Session, attempt: QuizAttempt, auto_submitted: bool = False) -> QuizAttempt:
    """Server-authoritative grading of a quiz attempt."""
    if attempt.status in ("submitted", "expired"):
        return attempt

    now = utcnow()
    started = ensure_utc(attempt.started_at)
    deadline = ensure_utc(attempt.deadline_at)
    effective_end = min(now, deadline) if auto_submitted else now

    question_ids: list[int] = json.loads(attempt.question_ids_json)
    quiz = db.query(Quiz).filter(Quiz.id == attempt.quiz_id).first()
    marks_per_q = quiz.marks_per_question if quiz else 10
    passing_pct = quiz.passing_percentage if quiz else 60

    answers_by_qid = {
        sa.question_id: sa
        for sa in db.query(SubmittedAnswer).filter(SubmittedAnswer.attempt_id == attempt.id).all()
    }

    correct_options = {
        opt.question_id: opt.id
        for opt in db.query(AnswerOption)
        .filter(AnswerOption.question_id.in_(question_ids), AnswerOption.is_correct == True)  # noqa: E712
        .all()
    }

    correct_count = 0
    for qid in question_ids:
        sa = answers_by_qid.get(qid)
        correct_opt_id = correct_options.get(qid)
        if sa is None:
            sa = SubmittedAnswer(
                attempt_id=attempt.id,
                question_id=qid,
                selected_option_id=None,
                is_correct=False,
                marks_awarded=0,
                answered_at=effective_end,
            )
            db.add(sa)
        else:
            is_right = sa.selected_option_id is not None and sa.selected_option_id == correct_opt_id
            sa.is_correct = is_right
            sa.marks_awarded = marks_per_q if is_right else 0
            if is_right:
                correct_count += 1

    total_q = len(question_ids)
    max_marks = total_q * marks_per_q
    score_marks = correct_count * marks_per_q
    score_pct = round((score_marks / max_marks) * 100, 2) if max_marks > 0 else 0.0
    passed = score_pct >= passing_pct

    attempt.correct_count = correct_count
    attempt.total_questions = total_q
    attempt.score_marks = score_marks
    attempt.max_marks = max_marks
    attempt.score_percentage = score_pct
    attempt.passed = passed
    attempt.auto_submitted = auto_submitted
    attempt.status = "expired" if auto_submitted else "submitted"
    attempt.submitted_at = effective_end
    attempt.time_taken_seconds = max(0, int((effective_end - started).total_seconds()))

    db.commit()
    db.refresh(attempt)
    return attempt


def check_and_expire_open_attempts(db: Session, user_id: int, quiz_id: int) -> Optional[QuizAttempt]:
    """Return an active in-progress attempt if still valid, or auto-finalize it if expired."""
    open_attempt = (
        db.query(QuizAttempt)
        .filter(
            QuizAttempt.user_id == user_id,
            QuizAttempt.quiz_id == quiz_id,
            QuizAttempt.status == "in_progress",
        )
        .order_by(QuizAttempt.id.desc())
        .first()
    )
    if not open_attempt:
        return None
    now = utcnow()
    if now >= ensure_utc(open_attempt.deadline_at):
        finalize_attempt(db, open_attempt, auto_submitted=True)
        return None
    return open_attempt


def compute_effective_quiz_status(quiz: Quiz, completed_attempts: list[QuizAttempt]) -> dict:
    if not completed_attempts:
        return {
            "status": "not_attempted",
            "effective_score_percentage": None,
            "best_score_percentage": None,
            "latest_score_percentage": None,
            "passed": False,
        }
    ordered = sorted(completed_attempts, key=lambda a: a.attempt_number)
    latest = ordered[-1]
    best = max(ordered, key=lambda a: a.score_percentage)

    if quiz.scoring_policy == "latest":
        effective = latest
    else:
        effective = best

    return {
        "status": "PASS" if effective.passed else "FAIL",
        "effective_score_percentage": effective.score_percentage,
        "best_score_percentage": best.score_percentage,
        "latest_score_percentage": latest.score_percentage,
        "passed": bool(effective.passed),
    }


def evaluate_retake_eligibility(
    db: Session, user: User, topic: Topic, quiz: Quiz
) -> dict:
    """Determine if a trainee can start or resume a quiz right now."""
    progress = (
        db.query(TopicProgress)
        .filter(TopicProgress.user_id == user.id, TopicProgress.topic_id == topic.id)
        .first()
    )
    topic_completed = bool(progress and progress.is_completed)

    active_attempt = check_and_expire_open_attempts(db, user.id, quiz.id)
    all_attempts = (
        db.query(QuizAttempt)
        .filter(QuizAttempt.user_id == user.id, QuizAttempt.quiz_id == quiz.id)
        .order_by(QuizAttempt.attempt_number.asc())
        .all()
    )
    completed_attempts = [a for a in all_attempts if a.status in ("submitted", "expired")]

    unused_approval = (
        db.query(RetakeApproval)
        .filter(
            RetakeApproval.user_id == user.id,
            RetakeApproval.quiz_id == quiz.id,
            RetakeApproval.consumed_by_attempt_id.is_(None),
        )
        .order_by(RetakeApproval.approved_at.asc())
        .first()
    )

    if active_attempt:
        return {
            "can_start": True,
            "can_resume": True,
            "active_attempt_id": active_attempt.id,
            "reason": None,
            "topic_completed": topic_completed,
            "attempts_used": len(all_attempts),
            "cooldown_remaining_seconds": 0,
            "has_admin_approval": bool(unused_approval),
            "completed_attempts": completed_attempts,
        }

    if not topic_completed and (not user.role or user.role.name != "admin"):
        return {
            "can_start": False,
            "can_resume": False,
            "active_attempt_id": None,
            "reason": "Complete the topic before starting the assessment.",
            "topic_completed": False,
            "attempts_used": len(all_attempts),
            "cooldown_remaining_seconds": 0,
            "has_admin_approval": bool(unused_approval),
            "completed_attempts": completed_attempts,
        }

    active_question_count = (
        db.query(Question)
        .filter(Question.quiz_id == quiz.id, Question.is_active == True)  # noqa: E712
        .count()
    )
    if active_question_count < quiz.questions_per_attempt:
        return {
            "can_start": False,
            "can_resume": False,
            "active_attempt_id": None,
            "reason": f"Assessment requires at least {quiz.questions_per_attempt} active questions (currently {active_question_count}).",
            "topic_completed": topic_completed,
            "attempts_used": len(all_attempts),
            "cooldown_remaining_seconds": 0,
            "has_admin_approval": bool(unused_approval),
            "completed_attempts": completed_attempts,
        }

    # Check retake rules on attempt 2+
    if len(completed_attempts) > 0:
        if quiz.max_attempts > 0 and len(completed_attempts) >= quiz.max_attempts and not unused_approval:
            return {
                "can_start": False,
                "can_resume": False,
                "active_attempt_id": None,
                "reason": f"Maximum attempts ({quiz.max_attempts}) reached. Contact an administrator to approve an additional retake.",
                "topic_completed": topic_completed,
                "attempts_used": len(all_attempts),
                "cooldown_remaining_seconds": 0,
                "has_admin_approval": False,
                "completed_attempts": completed_attempts,
            }

        if quiz.require_admin_approval and not unused_approval:
            return {
                "can_start": False,
                "can_resume": False,
                "active_attempt_id": None,
                "reason": "Administrator approval is required before retaking this assessment.",
                "topic_completed": topic_completed,
                "attempts_used": len(all_attempts),
                "cooldown_remaining_seconds": 0,
                "has_admin_approval": False,
                "completed_attempts": completed_attempts,
            }

        if quiz.cooldown_minutes > 0 and not unused_approval:
            last_sub = completed_attempts[-1].submitted_at
            if last_sub:
                unlock_at = ensure_utc(last_sub) + timedelta(minutes=quiz.cooldown_minutes)
                remaining = int((unlock_at - utcnow()).total_seconds())
                if remaining > 0:
                    return {
                        "can_start": False,
                        "can_resume": False,
                        "active_attempt_id": None,
                        "reason": f"Waiting period active between attempts. Try again in {max(1, remaining // 60)} minute(s).",
                        "topic_completed": topic_completed,
                        "attempts_used": len(all_attempts),
                        "cooldown_remaining_seconds": remaining,
                        "has_admin_approval": False,
                        "completed_attempts": completed_attempts,
                    }

    return {
        "can_start": True,
        "can_resume": False,
        "active_attempt_id": None,
        "reason": None,
        "topic_completed": topic_completed,
        "attempts_used": len(all_attempts),
        "cooldown_remaining_seconds": 0,
        "has_admin_approval": bool(unused_approval),
        "completed_attempts": completed_attempts,
    }


def start_or_resume_attempt(db: Session, user: User, topic: Topic, quiz: Quiz) -> tuple[QuizAttempt, bool]:
    """Start a new timed attempt or resume an active one. Returns (attempt, resumed)."""
    elig = evaluate_retake_eligibility(db, user, topic, quiz)
    if elig["can_resume"] and elig["active_attempt_id"]:
        attempt = db.query(QuizAttempt).filter(QuizAttempt.id == elig["active_attempt_id"]).first()
        return attempt, True

    if not elig["can_start"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=elig["reason"] or "Cannot start assessment.")

    active_questions = (
        db.query(Question)
        .filter(Question.quiz_id == quiz.id, Question.is_active == True)  # noqa: E712
        .all()
    )
    selected = random.sample(active_questions, quiz.questions_per_attempt)
    selected_ids = [q.id for q in selected]

    next_attempt_num = elig["attempts_used"] + 1
    now = utcnow()
    deadline = now + timedelta(minutes=quiz.time_limit_minutes)

    attempt = QuizAttempt(
        user_id=user.id,
        quiz_id=quiz.id,
        topic_id=topic.id,
        attempt_number=next_attempt_num,
        status="in_progress",
        question_ids_json=json.dumps(selected_ids),
        started_at=now,
        deadline_at=deadline,
        total_questions=len(selected_ids),
        max_marks=len(selected_ids) * quiz.marks_per_question,
    )
    db.add(attempt)
    db.flush()

    # Consume an admin retake approval if this is a retake
    if next_attempt_num > 1:
        approval = (
            db.query(RetakeApproval)
            .filter(
                RetakeApproval.user_id == user.id,
                RetakeApproval.quiz_id == quiz.id,
                RetakeApproval.consumed_by_attempt_id.is_(None),
            )
            .order_by(RetakeApproval.approved_at.asc())
            .first()
        )
        if approval:
            approval.consumed_by_attempt_id = attempt.id

    db.commit()
    db.refresh(attempt)
    return attempt, False


def serialize_attempt_for_taking(db: Session, attempt: QuizAttempt, resumed: bool = False) -> dict:
    """Serialize an active attempt WITHOUT exposing is_correct or explanation."""
    question_ids: list[int] = json.loads(attempt.question_ids_json)
    questions = (
        db.query(Question)
        .options(joinedload(Question.options))
        .filter(Question.id.in_(question_ids))
        .all()
    )
    q_map = {q.id: q for q in questions}
    saved = {
        sa.question_id: sa.selected_option_id
        for sa in db.query(SubmittedAnswer).filter(SubmittedAnswer.attempt_id == attempt.id).all()
    }
    now = utcnow()
    remaining_seconds = max(0, int((ensure_utc(attempt.deadline_at) - now).total_seconds()))

    ordered_questions = []
    for idx, qid in enumerate(question_ids, start=1):
        q = q_map[qid]
        ordered_questions.append(
            {
                "order": idx,
                "id": q.id,
                "question_text": q.question_text,
                "difficulty_level": q.difficulty_level,
                "selected_option_id": saved.get(q.id),
                "options": [
                    {
                        "id": opt.id,
                        "option_key": opt.option_key,
                        "option_text": opt.option_text,
                    }
                    for opt in sorted(q.options, key=lambda o: o.option_key)
                ],
            }
        )

    quiz = db.query(Quiz).filter(Quiz.id == attempt.quiz_id).first()
    return {
        "attempt_id": attempt.id,
        "quiz_id": attempt.quiz_id,
        "topic_id": attempt.topic_id,
        "quiz_title": quiz.title if quiz else "",
        "attempt_number": attempt.attempt_number,
        "status": attempt.status,
        "resumed": resumed,
        "started_at": ensure_utc(attempt.started_at),
        "deadline_at": ensure_utc(attempt.deadline_at),
        "server_time": now,
        "remaining_seconds": remaining_seconds,
        "total_questions": attempt.total_questions,
        "marks_per_question": quiz.marks_per_question if quiz else 10,
        "passing_percentage": quiz.passing_percentage if quiz else 60,
        "questions": ordered_questions,
    }


def serialize_attempt_result(db: Session, attempt: QuizAttempt) -> dict:
    """Serialize a completed attempt WITH correct answers and explanations."""
    if attempt.status == "in_progress":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Results are unavailable until the assessment is submitted.",
        )

    question_ids: list[int] = json.loads(attempt.question_ids_json)
    questions = (
        db.query(Question)
        .options(joinedload(Question.options))
        .filter(Question.id.in_(question_ids))
        .all()
    )
    q_map = {q.id: q for q in questions}
    answers = {
        sa.question_id: sa
        for sa in db.query(SubmittedAnswer).filter(SubmittedAnswer.attempt_id == attempt.id).all()
    }
    quiz = db.query(Quiz).filter(Quiz.id == attempt.quiz_id).first()

    breakdown = []
    for idx, qid in enumerate(question_ids, start=1):
        q = q_map.get(qid)
        if not q:
            continue
        sa = answers.get(qid)
        breakdown.append(
            {
                "order": idx,
                "question_id": q.id,
                "question_text": q.question_text,
                "difficulty_level": q.difficulty_level,
                "explanation": q.explanation,
                "selected_option_id": sa.selected_option_id if sa else None,
                "is_correct": bool(sa.is_correct) if sa else False,
                "marks_awarded": sa.marks_awarded if sa else 0,
                "options": [
                    {
                        "id": opt.id,
                        "option_key": opt.option_key,
                        "option_text": opt.option_text,
                        "is_correct": opt.is_correct,
                    }
                    for opt in sorted(q.options, key=lambda o: o.option_key)
                ],
            }
        )

    return {
        "attempt_id": attempt.id,
        "quiz_id": attempt.quiz_id,
        "topic_id": attempt.topic_id,
        "quiz_title": quiz.title if quiz else "",
        "attempt_number": attempt.attempt_number,
        "status": attempt.status,
        "result_label": "PASS" if attempt.passed else "FAIL",
        "passed": bool(attempt.passed),
        "auto_submitted": attempt.auto_submitted,
        "started_at": ensure_utc(attempt.started_at),
        "submitted_at": ensure_utc(attempt.submitted_at) if attempt.submitted_at else None,
        "time_taken_seconds": attempt.time_taken_seconds,
        "correct_count": attempt.correct_count,
        "total_questions": attempt.total_questions,
        "score_marks": attempt.score_marks,
        "max_marks": attempt.max_marks,
        "score_percentage": attempt.score_percentage,
        "passing_percentage": quiz.passing_percentage if quiz else 60,
        "breakdown": breakdown,
    }
