import React, { useEffect, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  ArrowLeft,
  ArrowRight,
  Award,
  BookOpen,
  CheckCircle2,
  ClipboardCheck,
  Clock,
  ExternalLink,
  Info,
  Lock,
} from "lucide-react";
import { apiRequest, formatDateTime, formatDuration } from "../api";
import Layout from "../components/Layout";

export default function TopicPage() {
  const { topicId } = useParams();
  const navigate = useNavigate();
  const [topic, setTopic] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [completing, setCompleting] = useState(false);
  const [activeSeconds, setActiveSeconds] = useState(0);
  const [isReadingActive, setIsReadingActive] = useState(true);

  const sessionIdRef = useRef(null);
  const lastInteractionRef = useRef(Date.now());
  const pendingSecondsRef = useRef(0);

  async function loadTopic() {
    setLoading(true);
    setError("");
    try {
      const data = await apiRequest(`/api/trainee/topics/${topicId}`);
      setTopic(data);
      setActiveSeconds(data.progress?.total_active_seconds || 0);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadTopic();
  }, [topicId]);

  // Active reading-time session tracking with idle & visibility gating
  useEffect(() => {
    let mounted = true;
    let tickInterval = null;
    let hbInterval = null;

    const markInteraction = () => {
      lastInteractionRef.current = Date.now();
    };

    const events = ["mousemove", "keydown", "scroll", "click", "touchstart"];
    events.forEach((evt) => window.addEventListener(evt, markInteraction, { passive: true }));

    apiRequest(`/api/trainee/topics/${topicId}/reading/start`, { method: "POST" })
      .then((res) => {
        if (!mounted) return;
        sessionIdRef.current = res.session_id;
        setActiveSeconds(res.total_active_seconds || 0);
      })
      .catch(() => {});

    // Tick every 1s only when tab is visible and user interacted within last 60s
    tickInterval = setInterval(() => {
      const visible = document.visibilityState === "visible";
      const idleMs = Date.now() - lastInteractionRef.current;
      const activelyReading = visible && idleMs < 60000;
      setIsReadingActive(activelyReading);
      if (activelyReading) {
        pendingSecondsRef.current += 1;
        setActiveSeconds((prev) => prev + 1);
      }
    }, 1000);

    // Send heartbeat to server every 15s
    hbInterval = setInterval(() => {
      const sid = sessionIdRef.current;
      if (!sid) return;
      const delta = pendingSecondsRef.current;
      pendingSecondsRef.current = 0;
      const visible = document.visibilityState === "visible";
      const idleMs = Date.now() - lastInteractionRef.current;
      const activeInt = idleMs < 60000;
      if (delta <= 0 && !visible) return;
      apiRequest(`/api/trainee/topics/${topicId}/reading/heartbeat`, {
        method: "POST",
        body: JSON.stringify({
          session_id: sid,
          delta_seconds: Math.min(delta, 30),
          is_visible: visible,
          is_active_interaction: activeInt,
        }),
      }).catch(() => {});
    }, 15000);

    const handleClose = () => {
      const sid = sessionIdRef.current;
      if (!sid) return;
      const finalDelta = Math.min(pendingSecondsRef.current, 30);
      pendingSecondsRef.current = 0;
      sessionIdRef.current = null;
      apiRequest(`/api/trainee/topics/${topicId}/reading/close`, {
        method: "POST",
        body: JSON.stringify({ session_id: sid, final_delta_seconds: finalDelta }),
        keepalive: true,
      }).catch(() => {});
    };

    window.addEventListener("beforeunload", handleClose);

    return () => {
      mounted = false;
      clearInterval(tickInterval);
      clearInterval(hbInterval);
      events.forEach((evt) => window.removeEventListener(evt, markInteraction));
      window.removeEventListener("beforeunload", handleClose);
      handleClose();
    };
  }, [topicId]);

  async function handleMarkCompleted() {
    setCompleting(true);
    try {
      await apiRequest(`/api/trainee/topics/${topicId}/complete`, { method: "POST" });
      await loadTopic();
    } catch (err) {
      setError(err.message);
    } finally {
      setCompleting(false);
    }
  }

  return (
    <Layout>
      {loading ? (
        <div className="text-sm text-sap-slate py-12 text-center">Loading topic...</div>
      ) : error ? (
        <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
      ) : (
        <div className="max-w-4xl mx-auto space-y-5">
          {/* Breadcrumbs */}
          <div className="flex flex-wrap items-center gap-1.5 text-xs text-sap-slate">
            <Link to="/dashboard" className="text-sap-blue hover:underline">My Training</Link>
            <span>/</span>
            <Link to={`/tracks/${topic.track_id}`} className="text-sap-blue hover:underline">
              {topic.track_title}
            </Link>
            <span>/</span>
            <Link to={`/modules/${topic.module_id}`} className="text-sap-blue hover:underline">
              {topic.module_title}
            </Link>
            <span>/</span>
            <span className="text-sap-navy font-medium">Topic {topic.topic_code}</span>
          </div>

          {/* Topic Header */}
          <div className="corp-card p-6">
            <div className="flex flex-wrap items-center justify-between gap-2 mb-2">
              <div className="flex flex-wrap items-center gap-2">
                <span className="text-xs font-mono font-semibold px-2.5 py-0.5 rounded bg-sap-blueLight text-sap-blue">
                  Topic {topic.topic_code}
                </span>
                {topic.audience_category && (
                  <span
                    className={`text-xs font-semibold px-2 py-0.5 rounded border ${
                      topic.audience_category === "Technical / Development"
                        ? "bg-indigo-50 text-indigo-800 border-indigo-200"
                        : "bg-teal-50 text-teal-800 border-teal-200"
                    }`}
                  >
                    {topic.audience_category}
                  </span>
                )}
                {topic.difficulty_level && (
                  <span className="text-xs px-2 py-0.5 rounded bg-sap-surface border border-sap-border text-sap-slate">
                    {topic.difficulty_level}
                  </span>
                )}
                {topic.priority && (
                  <span className="text-xs px-2 py-0.5 rounded bg-sap-surface border border-sap-border text-sap-slate">
                    Priority: {topic.priority}
                  </span>
                )}
                {topic.certification_reference && (
                  <span className="inline-flex items-center gap-1 text-xs px-2 py-0.5 rounded bg-amber-50 border border-amber-200 text-amber-800">
                    <Award className="w-3 h-3" /> {topic.certification_reference}
                  </span>
                )}
              </div>

              {topic.progress.is_completed ? (
                <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-sap-pass bg-green-50 border border-green-200 px-3 py-1 rounded">
                  <CheckCircle2 className="w-3.5 h-3.5" /> Completed
                </span>
              ) : (
                <span className="text-xs font-medium text-sap-slate bg-sap-surface border border-sap-border px-3 py-1 rounded">
                  In Progress
                </span>
              )}
            </div>

            <h1 className="text-2xl font-semibold text-sap-navy">{topic.title}</h1>

            <div className="mt-4 pt-4 border-t border-sap-border grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs">
              <div>
                <div className="text-sap-slate">Estimated Reading Time</div>
                <div className="font-semibold text-sap-navy mt-0.5 flex items-center gap-1">
                  <Clock className="w-3.5 h-3.5 text-sap-blue" />
                  {topic.estimated_reading_minutes} min
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Your Active Reading Time</div>
                <div className="font-semibold text-sap-navy mt-0.5 flex items-center gap-1.5 tabular-nums">
                  <span
                    className={`w-2 h-2 rounded-full ${isReadingActive ? "bg-sap-pass" : "bg-amber-400"}`}
                    title={isReadingActive ? "Actively tracking" : "Paused due to inactivity"}
                  />
                  {formatDuration(activeSeconds)}
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Target Audience</div>
                <div className="font-semibold text-sap-navy mt-0.5">
                  {topic.target_audience || "All Consultants"}
                </div>
              </div>
              <div>
                <div className="text-sap-slate">Visits</div>
                <div className="font-semibold text-sap-navy mt-0.5 tabular-nums">
                  {Math.max(1, topic.progress.visit_count || 1)}
                </div>
              </div>
            </div>
          </div>

          {/* Curriculum Overview & Objectives */}
          {(topic.short_description || topic.business_relevance || topic.curriculum_notes) && (
            <div className="corp-card p-6 space-y-4">
              <h2 className="text-sm font-semibold uppercase tracking-wider text-sap-slate">
                Curriculum Scope &amp; Objectives
              </h2>
              {topic.short_description && (
                <div>
                  <div className="text-xs font-semibold text-sap-navy mb-1">What It Covers</div>
                  <p className="text-sm text-sap-navy/90 leading-relaxed">{topic.short_description}</p>
                </div>
              )}
              {topic.business_relevance && (
                <div>
                  <div className="text-xs font-semibold text-sap-navy mb-1">Business Relevance</div>
                  <p className="text-sm text-sap-navy/90 leading-relaxed">{topic.business_relevance}</p>
                </div>
              )}
              {topic.curriculum_notes && (
                <div className="bg-sap-surface border border-sap-border rounded-md p-3.5 text-xs text-sap-navy/85 flex gap-2.5">
                  <Info className="w-4 h-4 text-sap-blue shrink-0 mt-0.5" />
                  <div>
                    <div className="font-semibold text-sap-navy mb-0.5">Curriculum Notes</div>
                    <p className="leading-relaxed">{topic.curriculum_notes}</p>
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Reading Material Section */}
          <div className="corp-card p-6">
            <div className="flex items-center justify-between mb-3">
              <h2 className="text-sm font-semibold uppercase tracking-wider text-sap-slate flex items-center gap-2">
                <BookOpen className="w-4 h-4 text-sap-blue" />
                Learning Material
              </h2>
              {topic.has_learning_content && topic.computed_word_count > 0 && (
                <span className="text-xs text-sap-slate">
                  {topic.computed_word_count.toLocaleString()} words (~{topic.estimated_reading_minutes} min at 200 wpm)
                </span>
              )}
            </div>

            {topic.has_learning_content ? (
              <div className="prose prose-sm max-w-none text-sap-navy whitespace-pre-wrap leading-7 border-t border-sap-border pt-4">
                {topic.learning_content}
              </div>
            ) : (
              <div className="bg-sap-surface border border-dashed border-sap-border rounded-md p-6 text-center">
                <p className="text-sm font-medium text-sap-navy">
                  Learning content will be available soon.
                </p>
                <p className="text-xs text-sap-slate mt-1">
                  Use the official curriculum learning resources below while internal reading notes are being published.
                </p>
              </div>
            )}
          </div>

          {/* Learning Resources */}
          <div className="corp-card p-6">
            <h2 className="text-sm font-semibold uppercase tracking-wider text-sap-slate mb-3">
              Learning Resources
            </h2>
            {topic.resources.length === 0 ? (
              <p className="text-sm text-sap-slate">No external resources listed for this topic.</p>
            ) : (
              <div className="divide-y divide-sap-border border border-sap-border rounded-md">
                {topic.resources.map((res) => (
                  <div
                    key={res.id}
                    className="p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3 bg-white"
                  >
                    <div className="min-w-0">
                      <div className="text-sm font-medium text-sap-navy">{res.title}</div>
                      <div className="text-xs text-sap-slate mt-0.5">
                        Format: {res.resource_format || "Curriculum Reference"}
                      </div>
                    </div>
                    {res.url ? (
                      <a
                        href={res.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="corp-btn-secondary !py-1.5 !px-3 text-xs shrink-0 !text-sap-blue !border-sap-blue/30 hover:!bg-sap-blueLight"
                      >
                        Open Resource
                        <ExternalLink className="w-3.5 h-3.5" />
                      </a>
                    ) : (
                      <span className="text-xs text-sap-slate italic shrink-0">
                        Reference title (no direct URL in curriculum)
                      </span>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Topic Completion & Assessment Unlock Panel */}
          <div className="corp-card p-6">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
              <div>
                <h2 className="text-base font-semibold text-sap-navy flex items-center gap-2">
                  <ClipboardCheck className="w-4 h-4 text-sap-blue" />
                  Topic Assessment
                </h2>
                {topic.quiz && (
                  <p className="text-xs text-sap-slate mt-1">
                    {topic.quiz.questions_per_attempt} scenario-based questions · {topic.quiz.marks_per_question} marks each (Total 100) ·{" "}
                    {topic.quiz.passing_percentage}% minimum to pass · {topic.quiz.time_limit_minutes} min server-enforced timer
                  </p>
                )}
              </div>

              <div className="flex flex-wrap items-center gap-3">
                {!topic.progress.is_completed ? (
                  <button
                    onClick={handleMarkCompleted}
                    disabled={completing}
                    className="corp-btn-primary"
                  >
                    <CheckCircle2 className="w-4 h-4" />
                    {completing ? "Marking Completed..." : "Mark as Completed"}
                  </button>
                ) : (
                  <span className="text-xs text-sap-pass font-medium">
                    Completed on {formatDateTime(topic.progress.completed_at)}
                  </span>
                )}

                {topic.quiz && (
                  <button
                    onClick={() => navigate(`/topics/${topic.id}/quiz`)}
                    disabled={!topic.progress.is_completed}
                    className={
                      topic.progress.is_completed
                        ? "corp-btn-primary !bg-sap-navy hover:!bg-[#121e2b]"
                        : "corp-btn-secondary"
                    }
                    title={
                      topic.progress.is_completed
                        ? "Proceed to timed assessment"
                        : "Mark this topic as completed first to unlock the assessment"
                    }
                  >
                    {!topic.progress.is_completed && <Lock className="w-3.5 h-3.5" />}
                    {topic.quiz.can_resume ? "Resume Assessment" : "Start Assessment"}
                  </button>
                )}
              </div>
            </div>

            {topic.quiz && topic.quiz.attempt_history?.length > 0 && (
              <div className="mt-4 pt-4 border-t border-sap-border">
                <div className="text-xs font-semibold text-sap-slate uppercase tracking-wider mb-2">
                  Your Assessment Attempts (Status:{" "}
                  <span className={topic.quiz.passed ? "text-sap-pass" : "text-sap-fail"}>
                    {topic.quiz.effective_status}
                  </span>{" "}
                  · Policy: {topic.quiz.scoring_policy} score)
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full text-xs text-left">
                    <thead className="text-sap-slate border-b border-sap-border">
                      <tr>
                        <th className="py-2 pr-3">Attempt</th>
                        <th className="py-2 pr-3">Score</th>
                        <th className="py-2 pr-3">Result</th>
                        <th className="py-2 pr-3">Time Taken</th>
                        <th className="py-2 pr-3">Submitted</th>
                        <th className="py-2 text-right">Review</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-sap-border/60">
                      {topic.quiz.attempt_history.map((att) => (
                        <tr key={att.attempt_id}>
                          <td className="py-2 pr-3 font-medium">#{att.attempt_number}</td>
                          <td className="py-2 pr-3 tabular-nums">
                            {att.score_marks}/{att.max_marks} ({att.score_percentage}%)
                          </td>
                          <td className="py-2 pr-3">
                            <span
                              className={`font-semibold px-2 py-0.5 rounded ${
                                att.result_label === "PASS"
                                  ? "bg-green-50 text-sap-pass"
                                  : "bg-red-50 text-sap-fail"
                              }`}
                            >
                              {att.result_label}
                            </span>
                          </td>
                          <td className="py-2 pr-3 tabular-nums">{formatDuration(att.time_taken_seconds)}</td>
                          <td className="py-2 pr-3">{formatDateTime(att.submitted_at)}</td>
                          <td className="py-2 text-right">
                            <Link
                              to={`/topics/${topic.id}/quiz?attempt=${att.attempt_id}`}
                              className="text-sap-blue hover:underline font-medium"
                            >
                              View Details
                            </Link>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}
          </div>

          {/* Previous / Next Topic Navigation */}
          <div className="flex items-center justify-between gap-4 pt-2">
            {topic.previous_topic ? (
              <Link to={`/topics/${topic.previous_topic.id}`} className="corp-btn-secondary">
                <ArrowLeft className="w-4 h-4" />
                <span className="truncate max-w-[200px] sm:max-w-xs">
                  {topic.previous_topic.topic_code}: {topic.previous_topic.title}
                </span>
              </Link>
            ) : (
              <div />
            )}

            {topic.next_topic ? (
              <Link to={`/topics/${topic.next_topic.id}`} className="corp-btn-secondary">
                <span className="truncate max-w-[200px] sm:max-w-xs">
                  {topic.next_topic.topic_code}: {topic.next_topic.title}
                </span>
                <ArrowRight className="w-4 h-4" />
              </Link>
            ) : (
              <Link to={`/tracks/${topic.track_id}`} className="corp-btn-secondary">
                Return to Track Overview
              </Link>
            )}
          </div>
        </div>
      )}
    </Layout>
  );
}
