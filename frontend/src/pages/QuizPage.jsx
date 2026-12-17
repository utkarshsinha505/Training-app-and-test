import React, { useCallback, useEffect, useRef, useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import {
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  Clock,
  Maximize2,
  ShieldAlert,
  XCircle,
} from "lucide-react";
import { apiRequest, formatDateTime, formatDuration } from "../api";
import Layout from "../components/Layout";

export default function QuizPage() {
  const { topicId } = useParams();
  const [searchParams] = useSearchParams();
  const reviewAttemptParam = searchParams.get("attempt");

  const [statusData, setStatusData] = useState(null);
  const [attempt, setAttempt] = useState(null);
  const [answers, setAnswers] = useState({});
  const [currentIdx, setCurrentIdx] = useState(0);
  const [remainingSeconds, setRemainingSeconds] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [savingNotice, setSavingNotice] = useState("");
  const [error, setError] = useState("");

  const deadlineMsRef = useRef(null);
  const answersRef = useRef({});
  const attemptRef = useRef(null);
  const statusRef = useRef(null);
  const submittedOnceRef = useRef(false);

  answersRef.current = answers;
  attemptRef.current = attempt;
  statusRef.current = statusData;

  const logActivity = useCallback((eventType, category, severity, details) => {
    const att = attemptRef.current;
    const st = statusRef.current;
    apiRequest("/api/activity/log", {
      method: "POST",
      body: JSON.stringify({
        event_type: eventType,
        category,
        severity,
        track_id: st?.track_id || null,
        module_id: st?.module_id || null,
        topic_id: Number(topicId),
        quiz_id: att?.quiz_id || st?.quiz_id || null,
        attempt_id: att?.attempt_id || null,
        details,
      }),
      keepalive: true,
    }).catch(() => {});
  }, [topicId]);

  const loadInitial = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const st = await apiRequest(`/api/quizzes/topics/${topicId}/status`);
      setStatusData(st);

      if (reviewAttemptParam) {
        const res = await apiRequest(`/api/quizzes/attempts/${reviewAttemptParam}/result`);
        setResult(res);
      } else if (st.can_resume && st.active_attempt_id) {
        // Automatically resume in-progress attempt without resetting timer
        const active = await apiRequest(`/api/quizzes/topics/${topicId}/start`, { method: "POST" });
        initializeAttempt(active);
        // Log page reload / resume event
        apiRequest("/api/activity/log", {
          method: "POST",
          body: JSON.stringify({
            event_type: "quiz_page_refresh",
            category: "confirmed_browser_event",
            severity: "medium",
            track_id: st.track_id,
            module_id: st.module_id,
            topic_id: Number(topicId),
            quiz_id: active.quiz_id,
            attempt_id: active.attempt_id,
            details: "Active quiz attempt resumed after page refresh or reconnect.",
          }),
        }).catch(() => {});
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, [topicId, reviewAttemptParam]);

  useEffect(() => {
    loadInitial();
  }, [loadInitial]);

  function initializeAttempt(data) {
    submittedOnceRef.current = false;
    setAttempt(data);
    setResult(null);
    setCurrentIdx(0);
    const initialMap = {};
    for (const q of data.questions) {
      if (q.selected_option_id) {
        initialMap[q.id] = q.selected_option_id;
      }
    }
    setAnswers(initialMap);
    // Align local countdown strictly against server remaining_seconds
    deadlineMsRef.current = Date.now() + data.remaining_seconds * 1000;
    setRemainingSeconds(data.remaining_seconds);
  }

  async function handleStartQuiz() {
    setError("");
    try {
      const data = await apiRequest(`/api/quizzes/topics/${topicId}/start`, { method: "POST" });
      initializeAttempt(data);
    } catch (err) {
      setError(err.message);
    }
  }

  const persistAnswers = useCallback(async (mapOverride) => {
    const att = attemptRef.current;
    if (!att || submittedOnceRef.current) return;
    const ansMap = mapOverride || answersRef.current;
    const payload = Object.entries(ansMap).map(([qid, oid]) => ({
      question_id: Number(qid),
      selected_option_id: oid,
    }));
    try {
      const resp = await apiRequest(`/api/quizzes/attempts/${att.attempt_id}/answers`, {
        method: "PUT",
        body: JSON.stringify({ answers: payload }),
      });
      if (resp.expired && resp.result) {
        submittedOnceRef.current = true;
        setAttempt(null);
        setResult(resp.result);
      } else if (typeof resp.remaining_seconds === "number") {
        deadlineMsRef.current = Date.now() + resp.remaining_seconds * 1000;
        setSavingNotice("Saved");
        setTimeout(() => setSavingNotice(""), 1500);
      }
    } catch {
      // keep silent during periodic autosave
    }
  }, []);

  const handleSubmitQuiz = useCallback(
    async (isAuto = false) => {
      const att = attemptRef.current;
      if (!att || submittedOnceRef.current) return;
      submittedOnceRef.current = true;
      setSubmitting(true);
      setError("");
      try {
        const payload = Object.entries(answersRef.current).map(([qid, oid]) => ({
          question_id: Number(qid),
          selected_option_id: oid,
        }));
        const res = await apiRequest(`/api/quizzes/attempts/${att.attempt_id}/submit`, {
          method: "POST",
          body: JSON.stringify({ answers: payload }),
        });
        setAttempt(null);
        setResult(res);
        // Refresh status summary in background
        apiRequest(`/api/quizzes/topics/${topicId}/status`).then(setStatusData).catch(() => {});
      } catch (err) {
        submittedOnceRef.current = false;
        setError(err.message || (isAuto ? "Auto-submit failed." : "Submission failed."));
      } finally {
        setSubmitting(false);
      }
    },
    [topicId]
  );

  // Server-anchored countdown timer & periodic autosave
  useEffect(() => {
    if (!attempt) return;
    const timer = setInterval(() => {
      if (!deadlineMsRef.current) return;
      const secs = Math.max(0, Math.ceil((deadlineMsRef.current - Date.now()) / 1000));
      setRemainingSeconds(secs);
      if (secs <= 0 && !submittedOnceRef.current) {
        handleSubmitQuiz(true);
      }
    }, 1000);

    const autosave = setInterval(() => {
      persistAnswers();
    }, 20000);

    return () => {
      clearInterval(timer);
      clearInterval(autosave);
    };
  }, [attempt, handleSubmitQuiz, persistAnswers]);

  // Anti-cheating & background browser activity monitoring (active only during quiz)
  useEffect(() => {
    if (!attempt) return;

    const onVisibilityChange = () => {
      if (document.visibilityState === "hidden") {
        logActivity("tab_switch", "confirmed_browser_event", "medium", "Browser tab became hidden during active assessment.");
      }
    };
    const onBlur = () => {
      logActivity("window_blur", "confirmed_browser_event", "medium", "Browser window lost focus during active assessment.");
    };
    const onCopy = (e) => {
      e.preventDefault();
      logActivity("copy_attempt", "confirmed_browser_event", "high", "Copy action attempted during active assessment.");
    };
    const onPaste = () => {
      logActivity("paste_attempt", "confirmed_browser_event", "high", "Paste action attempted during active assessment.");
    };
    const onContextMenu = (e) => {
      e.preventDefault();
      logActivity("right_click", "confirmed_browser_event", "low", "Right-click context menu attempted during active assessment.");
    };
    const onBeforePrint = () => {
      logActivity("print_attempt", "confirmed_browser_event", "high", "Browser print event triggered during active assessment.");
    };
    const onFullscreenChange = () => {
      if (!document.fullscreenElement) {
        logActivity("fullscreen_exit", "confirmed_browser_event", "medium", "Exited fullscreen mode during active assessment.");
      }
    };
    const onKeyDown = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "p") {
        e.preventDefault();
        logActivity("print_attempt", "confirmed_browser_event", "high", "Keyboard print shortcut (Ctrl/Cmd+P) detected.");
      }
      // Browser-detectable screenshot shortcut indicators (explicitly classified as suspicious_indicator, not OS proof)
      if (
        e.key === "PrintScreen" ||
        ((e.metaKey || e.ctrlKey) && e.shiftKey && ["3", "4", "5", "s"].includes(e.key.toLowerCase()))
      ) {
        logActivity(
          "screenshot_shortcut_detected",
          "suspicious_indicator",
          "high",
          `Browser keyboard event matching screenshot shortcut (${e.key}) detected. Note: OS-level capture tools cannot be verified by the browser.`
        );
      }
    };
    const onBeforeUnload = () => {
      logActivity("navigation_away", "confirmed_browser_event", "medium", "Navigated away from or reloaded active assessment page.");
    };

    document.addEventListener("visibilitychange", onVisibilityChange);
    window.addEventListener("blur", onBlur);
    document.addEventListener("copy", onCopy);
    document.addEventListener("paste", onPaste);
    document.addEventListener("contextmenu", onContextMenu);
    window.addEventListener("beforeprint", onBeforePrint);
    document.addEventListener("fullscreenchange", onFullscreenChange);
    window.addEventListener("keydown", onKeyDown);
    window.addEventListener("beforeunload", onBeforeUnload);

    return () => {
      document.removeEventListener("visibilitychange", onVisibilityChange);
      window.removeEventListener("blur", onBlur);
      document.removeEventListener("copy", onCopy);
      document.removeEventListener("paste", onPaste);
      document.removeEventListener("contextmenu", onContextMenu);
      window.removeEventListener("beforeprint", onBeforePrint);
      document.removeEventListener("fullscreenchange", onFullscreenChange);
      window.removeEventListener("keydown", onKeyDown);
      window.removeEventListener("beforeunload", onBeforeUnload);
    };
  }, [attempt, logActivity]);

  function selectOption(questionId, optionId) {
    const updated = { ...answers, [questionId]: optionId };
    setAnswers(updated);
    persistAnswers(updated);
  }

  function enterFullscreen() {
    if (document.documentElement.requestFullscreen) {
      document.documentElement.requestFullscreen().catch(() => {});
    }
  }

  const formatTimer = (secs) => {
    const s = Math.max(0, secs ?? 0);
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${String(m).padStart(2, "0")}:${String(r).padStart(2, "0")}`;
  };

  return (
    <Layout>
      <div className="max-w-4xl mx-auto space-y-5">
        {!attempt && (
          <div>
            <Link
              to={`/topics/${topicId}`}
              className="inline-flex items-center gap-1.5 text-xs font-medium text-sap-blue hover:underline"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              Back to Topic
            </Link>
          </div>
        )}

        {loading ? (
          <div className="text-sm text-sap-slate py-12 text-center">Loading assessment...</div>
        ) : error ? (
          <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
        ) : result ? (
          /* ---------- POST-SUBMISSION RESULT VIEW ---------- */
          <div className="space-y-5">
            <div className="corp-card p-6">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div>
                  <div className="text-xs font-semibold uppercase tracking-wider text-sap-slate">
                    Attempt #{result.attempt_number} · {result.quiz_title}
                  </div>
                  <div className="flex items-center gap-3 mt-2">
                    {result.passed ? (
                      <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded bg-green-50 border border-green-300 text-sap-pass font-bold text-sm">
                        <CheckCircle2 className="w-4 h-4" /> PASS
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded bg-red-50 border border-red-300 text-sap-fail font-bold text-sm">
                        <XCircle className="w-4 h-4" /> FAIL
                      </span>
                    )}
                    <span className="text-2xl font-bold text-sap-navy tabular-nums">
                      {result.score_marks}/{result.max_marks} ({result.score_percentage}%)
                    </span>
                  </div>
                  {result.auto_submitted && (
                    <p className="text-xs text-sap-warn mt-2">
                      This assessment was automatically submitted when the server timer expired.
                    </p>
                  )}
                </div>

                <div className="text-xs text-sap-slate space-y-1 sm:text-right">
                  <div>Correct Answers: {result.correct_count}/{result.total_questions}</div>
                  <div>Passing Criteria: {result.passing_percentage}%</div>
                  <div>Time Taken: {formatDuration(result.time_taken_seconds)}</div>
                  <div>Submitted: {formatDateTime(result.submitted_at)}</div>
                </div>
              </div>

              <div className="mt-5 pt-4 border-t border-sap-border flex flex-wrap gap-3">
                <Link to={`/topics/${topicId}`} className="corp-btn-secondary">
                  Return to Topic
                </Link>
                {statusData?.can_start && (
                  <button onClick={handleStartQuiz} className="corp-btn-primary">
                    Retake Assessment (New Randomized Questions)
                  </button>
                )}
              </div>
            </div>

            <div className="space-y-4">
              <h2 className="text-sm font-semibold uppercase tracking-wider text-sap-slate">
                Detailed Question Review
              </h2>
              {result.breakdown.map((item) => (
                <div key={item.question_id} className="corp-card p-5 space-y-3">
                  <div className="flex items-start justify-between gap-3">
                    <div className="text-xs font-semibold text-sap-slate">
                      Question {item.order} · {item.difficulty_level}
                    </div>
                    <span
                      className={`text-xs font-semibold px-2 py-0.5 rounded ${
                        item.is_correct ? "bg-green-50 text-sap-pass" : "bg-red-50 text-sap-fail"
                      }`}
                    >
                      {item.is_correct ? `+${item.marks_awarded} marks` : "0 marks"}
                    </span>
                  </div>
                  <p className="text-sm font-medium text-sap-navy leading-relaxed">{item.question_text}</p>
                  <div className="space-y-1.5">
                    {item.options.map((opt) => {
                      const isSelected = opt.id === item.selected_option_id;
                      let style = "border-sap-border bg-white text-sap-navy";
                      if (opt.is_correct) {
                        style = "border-green-400 bg-green-50/70 text-sap-navy";
                      } else if (isSelected && !opt.is_correct) {
                        style = "border-red-300 bg-red-50/70 text-sap-navy";
                      }
                      return (
                        <div key={opt.id} className={`p-3 rounded border text-xs flex items-start gap-2.5 ${style}`}>
                          <span className="font-bold shrink-0">{opt.option_key}.</span>
                          <span className="flex-1 leading-relaxed">{opt.option_text}</span>
                          {opt.is_correct && (
                            <span className="text-[11px] font-semibold text-sap-pass shrink-0">Correct</span>
                          )}
                          {isSelected && !opt.is_correct && (
                            <span className="text-[11px] font-semibold text-sap-fail shrink-0">Your Answer</span>
                          )}
                        </div>
                      );
                    })}
                  </div>
                  <div className="bg-sap-surface border border-sap-border rounded p-3 text-xs text-sap-navy/90">
                    <span className="font-semibold">Explanation: </span>
                    {item.explanation}
                  </div>
                </div>
              ))}
            </div>
          </div>
        ) : attempt ? (
          /* ---------- ACTIVE TIMED QUIZ VIEW ---------- */
          <div className="space-y-4 select-none">
            {/* Sticky Timer Bar */}
            <div className="corp-card p-4 sticky top-16 z-20 flex flex-wrap items-center justify-between gap-3">
              <div>
                <div className="text-xs text-sap-slate">
                  Attempt #{attempt.attempt_number} · Question {currentIdx + 1} of {attempt.questions.length}
                </div>
                <div className="text-sm font-semibold text-sap-navy truncate max-w-md">
                  {attempt.quiz_title}
                </div>
              </div>

              <div className="flex items-center gap-3">
                {savingNotice && <span className="text-xs text-sap-pass">{savingNotice}</span>}
                <button
                  type="button"
                  onClick={enterFullscreen}
                  className="corp-btn-secondary !px-2.5 !py-1.5 text-xs"
                  title="Enter Fullscreen"
                >
                  <Maximize2 className="w-3.5 h-3.5" />
                </button>
                <div
                  className={`flex items-center gap-1.5 px-3 py-1.5 rounded font-mono font-bold text-sm border tabular-nums ${
                    (remainingSeconds ?? 999) <= 120
                      ? "bg-red-50 text-sap-fail border-red-300"
                      : "bg-sap-blueLight text-sap-blue border-sap-blue/30"
                  }`}
                >
                  <Clock className="w-4 h-4" />
                  {formatTimer(remainingSeconds)}
                </div>
              </div>
            </div>

            {/* Question Palette */}
            <div className="corp-card p-4">
              <div className="flex flex-wrap gap-2">
                {attempt.questions.map((q, idx) => {
                  const answered = Boolean(answers[q.id]);
                  const active = idx === currentIdx;
                  return (
                    <button
                      key={q.id}
                      onClick={() => setCurrentIdx(idx)}
                      className={`w-9 h-9 rounded text-xs font-semibold border transition-colors ${
                        active
                          ? "bg-sap-blue text-white border-sap-blue"
                          : answered
                          ? "bg-sap-blueLight text-sap-blue border-sap-blue/40"
                          : "bg-white text-sap-slate border-sap-border hover:bg-sap-surface"
                      }`}
                    >
                      {idx + 1}
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Active Question Card */}
            {(() => {
              const q = attempt.questions[currentIdx];
              const selectedId = answers[q.id];
              return (
                <div className="corp-card p-6 space-y-5">
                  <div className="flex items-center justify-between text-xs text-sap-slate">
                    <span>
                      Question {currentIdx + 1} of {attempt.questions.length} ({attempt.marks_per_question} marks)
                    </span>
                    <span className="px-2 py-0.5 rounded bg-sap-surface border border-sap-border">
                      {q.difficulty_level}
                    </span>
                  </div>

                  <p className="text-base font-medium text-sap-navy leading-relaxed">{q.question_text}</p>

                  <div className="space-y-2.5">
                    {q.options.map((opt) => {
                      const isChecked = selectedId === opt.id;
                      return (
                        <label
                          key={opt.id}
                          onClick={() => selectOption(q.id, opt.id)}
                          className={`block p-4 rounded-md border cursor-pointer transition-colors ${
                            isChecked
                              ? "border-sap-blue bg-sap-blueLight/60 ring-1 ring-sap-blue"
                              : "border-sap-border bg-white hover:bg-sap-surface/60"
                          }`}
                        >
                          <div className="flex items-start gap-3">
                            <input
                              type="radio"
                              name={`q-${q.id}`}
                              checked={isChecked}
                              onChange={() => selectOption(q.id, opt.id)}
                              className="mt-1 accent-[#0070F2]"
                            />
                            <span className="font-semibold text-sm text-sap-navy shrink-0">
                              {opt.option_key}.
                            </span>
                            <span className="text-sm text-sap-navy leading-relaxed">{opt.option_text}</span>
                          </div>
                        </label>
                      );
                    })}
                  </div>

                  <div className="pt-4 border-t border-sap-border flex items-center justify-between gap-3">
                    <button
                      type="button"
                      disabled={currentIdx === 0}
                      onClick={() => setCurrentIdx((i) => Math.max(0, i - 1))}
                      className="corp-btn-secondary"
                    >
                      Previous
                    </button>

                    <div className="flex items-center gap-2">
                      {currentIdx < attempt.questions.length - 1 ? (
                        <button
                          type="button"
                          onClick={() => setCurrentIdx((i) => Math.min(attempt.questions.length - 1, i + 1))}
                          className="corp-btn-primary"
                        >
                          Next Question
                        </button>
                      ) : (
                        <button
                          type="button"
                          disabled={submitting}
                          onClick={() => handleSubmitQuiz(false)}
                          className="corp-btn-primary !bg-sap-pass hover:!bg-green-800"
                        >
                          {submitting ? "Submitting..." : "Submit Assessment"}
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              );
            })()}

            <div className="flex items-center justify-between bg-white border border-sap-border rounded-md px-4 py-3 text-xs text-sap-slate">
              <span>
                Answered: {Object.keys(answers).length}/{attempt.questions.length} questions · Answers auto-save to server.
              </span>
              <button
                type="button"
                disabled={submitting}
                onClick={() => {
                  if (
                    Object.keys(answers).length < attempt.questions.length &&
                    !window.confirm("You have unanswered questions. Submit assessment now?")
                  ) {
                    return;
                  }
                  handleSubmitQuiz(false);
                }}
                className="text-sap-blue font-semibold hover:underline"
              >
                Finish &amp; Submit Now
              </button>
            </div>
          </div>
        ) : (
          /* ---------- PRE-START BRIEFING VIEW ---------- */
          <div className="corp-card p-6 space-y-5">
            <div>
              <span className="text-xs font-mono font-semibold px-2 py-0.5 rounded bg-sap-blueLight text-sap-blue">
                Topic {statusData.topic_code}
              </span>
              <h1 className="text-xl font-semibold text-sap-navy mt-2">{statusData.title}</h1>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 p-4 bg-sap-surface rounded-md border border-sap-border text-xs">
              <div>
                <div className="text-sap-slate">Questions</div>
                <div className="font-semibold text-sap-navy text-sm mt-0.5">
                  {statusData.questions_per_attempt} Questions
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Scoring</div>
                <div className="font-semibold text-sap-navy text-sm mt-0.5">
                  {statusData.marks_per_question} Marks Each (100 Total)
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Passing Score</div>
                <div className="font-semibold text-sap-pass text-sm mt-0.5">
                  {statusData.passing_percentage}% Minimum
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Time Limit</div>
                <div className="font-semibold text-sap-navy text-sm mt-0.5">
                  {statusData.time_limit_minutes} Minutes (Server Timer)
                </div>
              </div>
            </div>

            <div className="bg-amber-50/70 border border-amber-200 rounded-md p-4 text-xs text-sap-navy space-y-1.5">
              <div className="font-semibold flex items-center gap-1.5 text-amber-900">
                <ShieldAlert className="w-4 h-4" /> Assessment Integrity &amp; Monitoring Notice
              </div>
              <p className="leading-relaxed">
                This assessment uses a server-authoritative countdown timer that cannot be reset by refreshing the page.
                Browser events such as tab switching, focus loss, copy/paste, right-click, print attempts, fullscreen exits,
                and supported browser keyboard shortcuts are logged for administrator review. Activity indicators never
                automatically fail an attempt.
              </p>
            </div>

            <div className="text-xs text-sap-slate flex flex-wrap gap-4">
              <span>Attempts used: {statusData.attempts_used}{statusData.max_attempts > 0 ? ` / ${statusData.max_attempts}` : " (unlimited)"}</span>
              <span>Scoring policy: {statusData.scoring_policy} score</span>
              {statusData.cooldown_minutes > 0 && <span>Retake cooldown: {statusData.cooldown_minutes} min</span>}
            </div>

            {!statusData.can_start ? (
              <div className="bg-red-50 border border-red-200 rounded-md p-4 text-xs text-sap-fail flex items-start gap-2">
                <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
                <span>{statusData.blocked_reason}</span>
              </div>
            ) : (
              <div className="flex items-center gap-3">
                <button onClick={handleStartQuiz} className="corp-btn-primary">
                  Start Timed Assessment
                </button>
                <Link to={`/topics/${topicId}`} className="corp-btn-secondary">
                  Cancel
                </Link>
              </div>
            )}
          </div>
        )}
      </div>
    </Layout>
  );
}
