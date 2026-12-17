import importlib
import logging
from typing import Any

from sqlalchemy.orm import Session

from app.config import settings
from app.models import AnswerOption, Question, Quiz, Role, Topic, TrainingTrack, User
from app.security import hash_password
from app.services.csv_importer import import_all_bundled_csvs

logger = logging.getLogger(__name__)


SEED_MODULES = [
    ("track-1-sap-joule", "app.seeds.q_track1_m1_m3"),
    ("track-1-sap-joule", "app.seeds.q_track1_m4_m6"),
    ("track-2-sap-btp-clean-core", "app.seeds.q_track2_m1_m2a"),
    ("track-2-sap-btp-clean-core", "app.seeds.q_track2_m2b_m3"),
    ("track-2-sap-btp-clean-core", "app.seeds.q_track2_m4_m6"),
]


def ensure_roles_and_default_admin(db: Session) -> None:
    for role_name, desc in [
        ("admin", "Portal administrator with full curriculum, user, quiz, and analytics access"),
        ("trainee", "Employee/trainee with access strictly to assigned training tracks"),
    ]:
        role = db.query(Role).filter(Role.name == role_name).first()
        if not role:
            db.add(Role(name=role_name, description=desc))
    db.flush()

    admin_role = db.query(Role).filter(Role.name == "admin").first()
    existing_admin = db.query(User).filter(User.role_id == admin_role.id).first()
    if not existing_admin:
        db.add(
            User(
                email=settings.DEFAULT_ADMIN_EMAIL.lower(),
                full_name=settings.DEFAULT_ADMIN_NAME,
                password_hash=hash_password(settings.DEFAULT_ADMIN_PASSWORD),
                role_id=admin_role.id,
                is_active=True,
            )
        )
    db.commit()


def seed_question_banks(db: Session) -> dict[str, Any]:
    inserted = 0
    topics_seeded = 0

    for track_slug, module_path in SEED_MODULES:
        track = db.query(TrainingTrack).filter(TrainingTrack.slug == track_slug).first()
        if not track:
            continue
        try:
            mod = importlib.import_module(module_path)
        except ModuleNotFoundError:
            logger.warning("Question seed module %s not found yet; skipping.", module_path)
            continue

        questions_by_code: dict[str, list[dict]] = getattr(mod, "QUESTIONS", {})
        for topic_code, q_list in questions_by_code.items():
            topic = (
                db.query(Topic)
                .filter(Topic.track_id == track.id, Topic.topic_code == str(topic_code))
                .first()
            )
            if not topic:
                continue
            quiz = db.query(Quiz).filter(Quiz.topic_id == topic.id).first()
            if not quiz:
                quiz = Quiz(
                    topic_id=topic.id,
                    title=f"Assessment: {topic.topic_code} - {topic.title}",
                )
                db.add(quiz)
                db.flush()

            existing_texts = {
                q.question_text
                for q in db.query(Question.question_text).filter(Question.quiz_id == quiz.id).all()
            }
            added_here = 0
            for q_data in q_list:
                q_text = q_data["question"].strip()
                if q_text in existing_texts:
                    continue
                question = Question(
                    quiz_id=quiz.id,
                    topic_id=topic.id,
                    question_text=q_text,
                    explanation=q_data["explanation"].strip(),
                    difficulty_level=q_data.get("difficulty", "Intermediate"),
                    is_active=True,
                )
                db.add(question)
                db.flush()
                correct_key = q_data["correct"].strip().upper()
                for opt_key in ("A", "B", "C", "D"):
                    db.add(
                        AnswerOption(
                            question_id=question.id,
                            option_key=opt_key,
                            option_text=q_data["options"][opt_key].strip(),
                            is_correct=(opt_key == correct_key),
                        )
                    )
                existing_texts.add(q_text)
                inserted += 1
                added_here += 1
            if added_here > 0:
                topics_seeded += 1

    db.commit()
    return {"topics_seeded": topics_seeded, "questions_inserted": inserted}


def run_startup_seed(db: Session) -> dict[str, Any]:
    ensure_roles_and_default_admin(db)
    csv_results = import_all_bundled_csvs(db)
    q_results = seed_question_banks(db)
    return {"csv_import": csv_results, "question_seed": q_results}
