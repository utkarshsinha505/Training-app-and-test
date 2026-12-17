import asyncio
from datetime import datetime, timedelta, timezone

import httpx
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.database import Base, get_db
from app.main import app
from app.models import AnswerOption, QuizAttempt, Topic
from app.services.csv_importer import import_all_bundled_csvs
from app.services.seed_service import run_startup_seed


class SyncASGIClient:
    """Synchronous wrapper around httpx.ASGITransport (avoids BlockingPortal hang on Windows)."""

    def __init__(self, asgi_app):
        self._app = asgi_app

    def request(self, method: str, url: str, **kwargs) -> httpx.Response:
        async def _call():
            transport = httpx.ASGITransport(app=self._app)
            async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
                return await client.request(method, url, **kwargs)

        return asyncio.run(_call())

    def get(self, url: str, **kwargs) -> httpx.Response:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs) -> httpx.Response:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs) -> httpx.Response:
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs) -> httpx.Response:
        return self.request("DELETE", url, **kwargs)


@pytest.fixture(scope="module")
def client_and_session(tmp_path_factory):
    settings.AUTO_SEED_ON_STARTUP = False
    db_file = tmp_path_factory.mktemp("data") / "test_sap_portal.db"
    engine = create_engine(
        f"sqlite:///{db_file.as_posix()}",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    # Run startup seed (roles, default admin, CSV import, all 66 topic question banks)
    db = TestingSessionLocal()
    try:
        run_startup_seed(db)
    finally:
        db.close()

    def override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    client = SyncASGIClient(app)
    yield client, TestingSessionLocal

    app.dependency_overrides.clear()
    engine.dispose()


def _login(client: SyncASGIClient, email: str, password: str) -> dict:
    resp = client.post("/api/auth/login", json={"email": email, "password": password})
    assert resp.status_code == 200, resp.text
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_01_admin_login_and_curriculum_integrity(client_and_session):
    client, SessionLocal = client_and_session
    admin_headers = _login(client, "admin@sap-portal.internal", "Admin@SAP2026!")

    tracks_resp = client.get("/api/admin/tracks", headers=admin_headers)
    assert tracks_resp.status_code == 200
    tracks = tracks_resp.json()
    assert len(tracks) == 2

    t1 = next(t for t in tracks if t["slug"] == "track-1-sap-joule")
    t2 = next(t for t in tracks if t["slug"] == "track-2-sap-btp-clean-core")

    # Verify exact Track 1 (Functional / AI Business) and Track 2 (Technical / Development) designations
    assert t1["audience_label"] == "Functional / AI Business"
    assert t2["audience_label"] == "Technical / Development"

    # Track 1: 6 modules, exactly 22 topics in exact sequence 1..22
    assert t1["total_modules"] == 6
    assert t1["total_topics"] == 22
    t1_codes = [tp["topic_code"] for m in t1["modules"] for tp in m["topics"]]
    assert t1_codes == [str(i) for i in range(1, 23)]
    assert t1["modules"][0]["topics"][0]["title"] == "What is Joule?"
    assert t1["modules"][5]["topics"][2]["title"] == "SAP Joule Studio Developer Certification (Free until 31 Dec 2026)"

    # Track 2: 6 modules, all 44 topics from CSV in exact order (zero skipped)
    assert t2["total_modules"] == 6
    assert t2["total_topics"] == 44
    t2_codes = [tp["topic_code"] for m in t2["modules"] for tp in m["topics"]]
    assert t2_codes[0] == "1.1"
    assert t2_codes[-1] == "6.3"

    # Verify every topic has NO placeholder learning content initially, and >=12 active questions
    for tr in tracks:
        for mod in tr["modules"]:
            for tp in mod["topics"]:
                assert tp["has_learning_content"] is False
                assert tp["audience_category"] in ("Functional / AI Business", "Technical / Development")
                assert tp["quiz"] is not None
                assert tp["quiz"]["active_question_count"] >= 12, (
                    f"Topic {tp['topic_code']} ({tp['title']}) has only {tp['quiz']['active_question_count']} questions"
                )

    # Verify idempotent re-import creates zero duplicates
    db = SessionLocal()
    try:
        import_all_bundled_csvs(db)
        assert db.query(Topic).count() == 66
    finally:
        db.close()


def test_02_user_provisioning_and_strict_track_isolation(client_and_session):
    client, _ = client_and_session
    admin_headers = _login(client, "admin@sap-portal.internal", "Admin@SAP2026!")
    tracks = client.get("/api/admin/tracks", headers=admin_headers).json()
    t1 = next(t for t in tracks if t["slug"] == "track-1-sap-joule")
    t2 = next(t for t in tracks if t["slug"] == "track-2-sap-btp-clean-core")

    # Create trainee assigned Track 1 only
    r1 = client.post(
        "/api/admin/users",
        headers=admin_headers,
        json={
            "email": "trainee.t1@company.com",
            "full_name": "Alice Joule",
            "password": "Password123!",
            "role": "trainee",
            "track_ids": [t1["id"]],
        },
    )
    assert r1.status_code == 201

    # Create trainee assigned Track 2 only
    r2 = client.post(
        "/api/admin/users",
        headers=admin_headers,
        json={
            "email": "trainee.t2@company.com",
            "full_name": "Bob CleanCore",
            "password": "Password123!",
            "role": "trainee",
            "track_ids": [t2["id"]],
        },
    )
    assert r2.status_code == 201

    # Create trainee assigned BOTH tracks
    r3 = client.post(
        "/api/admin/users",
        headers=admin_headers,
        json={
            "email": "trainee.both@company.com",
            "full_name": "Carol Architect",
            "password": "Password123!",
            "role": "trainee",
            "track_ids": [t1["id"], t2["id"]],
        },
    )
    assert r3.status_code == 201

    # Verify Track 1 trainee sees ONLY Track 1 and gets 403 on Track 2
    h1 = _login(client, "trainee.t1@company.com", "Password123!")
    dash1 = client.get("/api/trainee/dashboard", headers=h1).json()
    assert len(dash1["tracks"]) == 1
    assert dash1["tracks"][0]["id"] == t1["id"]
    assert "Functional" in dash1["tracks"][0]["audience_label"]

    assert client.get(f"/api/trainee/tracks/{t1['id']}", headers=h1).status_code == 200
    assert client.get(f"/api/trainee/tracks/{t2['id']}", headers=h1).status_code == 403
    t2_first_topic_id = t2["modules"][0]["topics"][0]["id"]
    assert client.get(f"/api/trainee/topics/{t2_first_topic_id}", headers=h1).status_code == 403
    assert client.post(f"/api/quizzes/topics/{t2_first_topic_id}/start", headers=h1).status_code == 403

    # Verify Track 2 trainee sees ONLY Track 2 and gets 403 on Track 1
    h2 = _login(client, "trainee.t2@company.com", "Password123!")
    dash2 = client.get("/api/trainee/dashboard", headers=h2).json()
    assert len(dash2["tracks"]) == 1
    assert dash2["tracks"][0]["id"] == t2["id"]
    assert client.get(f"/api/trainee/tracks/{t1['id']}", headers=h2).status_code == 403

    # Verify Both-tracks trainee sees both tracks separately
    h3 = _login(client, "trainee.both@company.com", "Password123!")
    dash3 = client.get("/api/trainee/dashboard", headers=h3).json()
    assert len(dash3["tracks"]) == 2


def test_03_reading_time_content_and_topic_completion(client_and_session):
    client, _ = client_and_session
    admin_headers = _login(client, "admin@sap-portal.internal", "Admin@SAP2026!")
    h1 = _login(client, "trainee.t1@company.com", "Password123!")

    tracks = client.get("/api/admin/tracks", headers=admin_headers).json()
    t1 = next(t for t in tracks if t["slug"] == "track-1-sap-joule")
    topic1 = t1["modules"][0]["topics"][0]

    # Before admin publishes content, trainee sees exact empty message & SharePoint/blog resources
    tp_resp = client.get(f"/api/trainee/topics/{topic1['id']}", headers=h1)
    assert tp_resp.status_code == 200
    tp_data = tp_resp.json()
    assert tp_data["empty_content_message"] == "Learning content will be available soon."
    assert len(tp_data["resources"]) >= 2
    assert any("sharepoint.com" in (r["url"] or "") for r in tp_data["resources"])
    assert any("zequance.ai" in (r["url"] or "") for r in tp_data["resources"])

    # Admin adds 600-word learning content -> estimated reading time = 600 / 200 = 3 min
    words_600 = " ".join(["sap"] * 600)
    upd = client.put(
        f"/api/admin/topics/{topic1['id']}",
        headers=admin_headers,
        json={"learning_content": words_600},
    )
    assert upd.status_code == 200
    assert upd.json()["computed_word_count"] == 600
    assert upd.json()["estimated_reading_minutes"] == 3

    # Reading session tracking: active heartbeat counts, idle/hidden heartbeat adds 0
    start = client.post(f"/api/trainee/topics/{topic1['id']}/reading/start", headers=h1).json()
    sid = start["session_id"]

    hb_idle = client.post(
        f"/api/trainee/topics/{topic1['id']}/reading/heartbeat",
        headers=h1,
        json={"session_id": sid, "delta_seconds": 15, "is_visible": False, "is_active_interaction": False},
    ).json()
    assert hb_idle["credited_seconds"] == 0

    hb_active = client.post(
        f"/api/trainee/topics/{topic1['id']}/reading/heartbeat",
        headers=h1,
        json={"session_id": sid, "delta_seconds": 2, "is_visible": True, "is_active_interaction": True},
    ).json()
    assert hb_active["credited_seconds"] > 0

    close_resp = client.post(
        f"/api/trainee/topics/{topic1['id']}/reading/close",
        headers=h1,
        json={"session_id": sid, "final_delta_seconds": 0},
    )
    assert close_resp.status_code == 200

    # Quiz MUST be locked before topic completion
    locked_start = client.post(f"/api/quizzes/topics/{topic1['id']}/start", headers=h1)
    assert locked_start.status_code == 400
    assert "Complete the topic" in locked_start.json()["detail"]

    # Mark topic completed -> unlocks quiz
    comp = client.post(f"/api/trainee/topics/{topic1['id']}/complete", headers=h1)
    assert comp.status_code == 200
    assert comp.json()["is_completed"] is True
    assert comp.json()["assessment_unlocked"] is True


def test_04_quiz_engine_timer_scoring_retakes_and_monitoring(client_and_session):
    client, SessionLocal = client_and_session
    admin_headers = _login(client, "admin@sap-portal.internal", "Admin@SAP2026!")
    h1 = _login(client, "trainee.t1@company.com", "Password123!")

    tracks = client.get("/api/admin/tracks", headers=admin_headers).json()
    t1 = next(t for t in tracks if t["slug"] == "track-1-sap-joule")
    topic1 = t1["modules"][0]["topics"][0]

    # Start Attempt #1 -> exactly 10 questions, NO is_correct or explanation leaked
    att1 = client.post(f"/api/quizzes/topics/{topic1['id']}/start", headers=h1).json()
    assert att1["attempt_number"] == 1
    assert len(att1["questions"]) == 10
    for q in att1["questions"]:
        assert "explanation" not in q
        for opt in q["options"]:
            assert "is_correct" not in opt

    # Refresh / resume returns the SAME attempt & deadline without resetting timer
    resumed = client.post(f"/api/quizzes/topics/{topic1['id']}/start", headers=h1).json()
    assert resumed["attempt_id"] == att1["attempt_id"]
    assert resumed["resumed"] is True
    assert resumed["deadline_at"] == att1["deadline_at"]

    # Log browser monitoring events (confirmed event + suspicious indicator)
    ev1 = client.post(
        "/api/activity/log",
        headers=h1,
        json={
            "event_type": "tab_switch",
            "category": "confirmed_browser_event",
            "severity": "medium",
            "topic_id": topic1["id"],
            "quiz_id": att1["quiz_id"],
            "attempt_id": att1["attempt_id"],
            "details": "Switched tab briefly",
        },
    )
    assert ev1.status_code == 200
    ev2 = client.post(
        "/api/activity/log",
        headers=h1,
        json={
            "event_type": "screenshot_shortcut_detected",
            "category": "suspicious_indicator",
            "severity": "high",
            "topic_id": topic1["id"],
            "quiz_id": att1["quiz_id"],
            "attempt_id": att1["attempt_id"],
            "details": "PrintScreen key detected in browser",
        },
    )
    assert ev2.status_code == 200

    # Look up correct options from DB to test exact 50% FAIL then 60% PASS
    db = SessionLocal()
    try:
        correct_map = {
            o.question_id: o.id
            for o in db.query(AnswerOption).filter(AnswerOption.is_correct == True).all()  # noqa: E712
        }
    finally:
        db.close()

    # Attempt #1: answer 5 correctly, 5 wrongly -> 50% FAIL
    answers_fail = []
    for idx, q in enumerate(att1["questions"]):
        right_id = correct_map[q["id"]]
        wrong_id = next(o["id"] for o in q["options"] if o["id"] != right_id)
        answers_fail.append({"question_id": q["id"], "selected_option_id": right_id if idx < 5 else wrong_id})

    save_r = client.put(
        f"/api/quizzes/attempts/{att1['attempt_id']}/answers",
        headers=h1,
        json={"answers": answers_fail},
    )
    assert save_r.status_code == 200
    assert save_r.json()["saved"] is True

    sub1 = client.post(f"/api/quizzes/attempts/{att1['attempt_id']}/submit", headers=h1, json={}).json()
    assert sub1["score_marks"] == 50
    assert sub1["max_marks"] == 100
    assert sub1["score_percentage"] == 50.0
    assert sub1["passed"] is False
    assert sub1["result_label"] == "FAIL"
    assert len(sub1["breakdown"]) == 10

    # Attempt #2 (Retake): answer 6 correctly, 4 wrongly -> 60% PASS (even though suspicious events were logged!)
    att2 = client.post(f"/api/quizzes/topics/{topic1['id']}/start", headers=h1).json()
    assert att2["attempt_number"] == 2
    assert att2["attempt_id"] != att1["attempt_id"]

    answers_pass = []
    for idx, q in enumerate(att2["questions"]):
        right_id = correct_map[q["id"]]
        wrong_id = next(o["id"] for o in q["options"] if o["id"] != right_id)
        answers_pass.append({"question_id": q["id"], "selected_option_id": right_id if idx < 6 else wrong_id})

    sub2 = client.post(
        f"/api/quizzes/attempts/{att2['attempt_id']}/submit",
        headers=h1,
        json={"answers": answers_pass},
    ).json()
    assert sub2["score_marks"] == 60
    assert sub2["score_percentage"] == 60.0
    assert sub2["passed"] is True
    assert sub2["result_label"] == "PASS"

    # Attempt #3: test server-authoritative expiration auto-submit
    att3 = client.post(f"/api/quizzes/topics/{topic1['id']}/start", headers=h1).json()
    assert att3["attempt_number"] == 3
    db = SessionLocal()
    try:
        row = db.query(QuizAttempt).filter(QuizAttempt.id == att3["attempt_id"]).first()
        row.deadline_at = datetime.now(timezone.utc) - timedelta(seconds=10)
        db.commit()
    finally:
        db.close()

    late_save = client.put(
        f"/api/quizzes/attempts/{att3['attempt_id']}/answers",
        headers=h1,
        json={"answers": []},
    ).json()
    assert late_save["expired"] is True
    assert late_save["result"]["auto_submitted"] is True
    assert late_save["result"]["status"] == "expired"

    # Verify all 3 attempts are preserved independently (never overwritten)
    st = client.get(f"/api/quizzes/topics/{topic1['id']}/status", headers=h1).json()
    assert len(st["attempts"]) == 3
    assert st["best_score_percentage"] == 60.0
    assert st["passed"] is True  # default policy = highest


def test_05_admin_reports_activity_logs_and_csv_exports(client_and_session):
    client, _ = client_and_session
    admin_headers = _login(client, "admin@sap-portal.internal", "Admin@SAP2026!")

    overview = client.get("/api/admin/overview", headers=admin_headers).json()
    assert overview["total_users"] >= 4
    assert overview["track1_participants"] == 2
    assert overview["track2_participants"] == 2
    assert overview["total_graded_attempts"] == 3
    assert overview["suspicious_activity_events"] >= 2

    perf = client.get("/api/admin/reports/performance", headers=admin_headers).json()
    assert len(perf) >= 3

    perf_csv = client.get("/api/admin/reports/performance/export", headers=admin_headers)
    assert perf_csv.status_code == 200
    assert "text/csv" in perf_csv.headers["content-type"]
    assert "Alice Joule" in perf_csv.text

    act_logs = client.get("/api/admin/activity-logs?severity=high", headers=admin_headers).json()
    assert len(act_logs) >= 1
    assert act_logs[0]["event_type"] == "screenshot_shortcut_detected"
    assert act_logs[0]["category"] == "suspicious_indicator"

    act_csv = client.get("/api/admin/activity-logs/export", headers=admin_headers)
    assert act_csv.status_code == 200
    assert "screenshot_shortcut_detected" in act_csv.text

    audit = client.get("/api/admin/audit-logs", headers=admin_headers).json()
    assert len(audit) >= 3
