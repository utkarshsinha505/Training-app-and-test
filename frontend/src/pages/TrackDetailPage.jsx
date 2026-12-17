import React, { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft, CheckCircle2, ChevronRight, Clock, FileText, FolderOpen } from "lucide-react";
import { apiRequest } from "../api";
import Layout from "../components/Layout";

export default function TrackDetailPage() {
  const { trackId } = useParams();
  const [track, setTrack] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  function audienceBadgeStyle(cat) {
    if (cat === "Technical / Development") return "bg-indigo-50 text-indigo-800 border-indigo-200";
    return "bg-teal-50 text-teal-800 border-teal-200";
  }

  useEffect(() => {
    setLoading(true);
    apiRequest(`/api/trainee/tracks/${trackId}`)
      .then(setTrack)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [trackId]);

  return (
    <Layout>
      <div className="mb-4">
        <Link to="/dashboard" className="inline-flex items-center gap-1.5 text-xs font-medium text-sap-blue hover:underline">
          <ArrowLeft className="w-3.5 h-3.5" />
          Back to My Training
        </Link>
      </div>

      {loading ? (
        <div className="text-sm text-sap-slate py-12 text-center">Loading track modules...</div>
      ) : error ? (
        <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
      ) : (
        <div className="space-y-6">
          <div className="corp-card p-6">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
              <div>
                <div className="flex flex-wrap items-center gap-2 mb-1.5">
                  <span className="text-[11px] font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-sap-blueLight text-sap-blue">
                    {track.slug === "track-2-sap-btp-clean-core" ? "Track 2" : "Track 1"}
                  </span>
                  <span
                    className={`text-xs font-semibold px-2.5 py-0.5 rounded border ${
                      track.slug === "track-2-sap-btp-clean-core"
                        ? "bg-indigo-50 border-indigo-200 text-indigo-800"
                        : "bg-teal-50 border-teal-200 text-teal-800"
                    }`}
                  >
                    {track.audience_label}
                  </span>
                </div>
                <h1 className="text-xl font-semibold text-sap-navy">{track.title}</h1>
                {track.focus_description ? (
                  <p className="text-sm text-sap-slate mt-1 max-w-3xl">{track.focus_description}</p>
                ) : track.description ? (
                  <p className="text-sm text-sap-slate mt-1 max-w-3xl">{track.description}</p>
                ) : null}
              </div>
              <div className="text-left sm:text-right shrink-0">
                <div className="text-2xl font-bold text-sap-blue tabular-nums">
                  {track.completion_percentage}%
                </div>
                <div className="text-xs text-sap-slate">
                  {track.topics_completed}/{track.total_topics} topics completed · {track.quizzes_passed}/{track.total_topics} assessments passed
                </div>
              </div>
            </div>
            <div className="mt-4 w-full h-2 bg-sap-surface rounded-full overflow-hidden border border-sap-border/60">
              <div
                className="h-full bg-sap-blue transition-all"
                style={{ width: `${Math.min(100, track.completion_percentage)}%` }}
              />
            </div>
          </div>

          <div className="space-y-4">
            {track.modules.map((mod) => (
              <div key={mod.id} className="corp-card overflow-hidden">
                <div className="px-5 py-4 bg-white border-b border-sap-border flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="flex items-start gap-3">
                    <div className="w-8 h-8 rounded bg-sap-blueLight text-sap-blue flex items-center justify-center font-semibold text-sm shrink-0">
                      {mod.module_number}
                    </div>
                    <div>
                      <h2 className="text-base font-semibold text-sap-navy">{mod.title}</h2>
                      <div className="text-xs text-sap-slate mt-0.5">
                        {mod.completed_topics}/{mod.total_topics} topics completed · {mod.passed_quizzes}/{mod.total_topics} quizzes passed
                      </div>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 shrink-0">
                    <div className="w-28 hidden sm:block">
                      <div className="h-1.5 bg-sap-surface rounded-full overflow-hidden">
                        <div
                          className="h-full bg-sap-blue"
                          style={{ width: `${Math.min(100, mod.completion_percentage)}%` }}
                        />
                      </div>
                    </div>
                    <Link
                      to={`/modules/${mod.id}`}
                      className="corp-btn-secondary !py-1.5 !px-3 text-xs"
                    >
                      <FolderOpen className="w-3.5 h-3.5" />
                      Open Module
                    </Link>
                  </div>
                </div>

                <div className="divide-y divide-sap-border/70">
                  {mod.topics.map((topic) => (
                    <Link
                      key={topic.id}
                      to={`/topics/${topic.id}`}
                      className="px-5 py-3 flex items-center justify-between gap-4 hover:bg-sap-surface/70 transition-colors"
                    >
                      <div className="flex items-start gap-3 min-w-0">
                        <span className="text-xs font-mono font-semibold text-sap-slate w-8 shrink-0 pt-0.5">
                          {topic.topic_code}
                        </span>
                        <div className="min-w-0">
                          <div className="text-sm font-medium text-sap-navy truncate">
                            {topic.title}
                          </div>
                          <div className="flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-sap-slate mt-0.5">
                            {topic.audience_category && (
                              <span
                                className={`px-1.5 py-0.2 border rounded text-[11px] font-medium ${audienceBadgeStyle(
                                  topic.audience_category
                                )}`}
                              >
                                {topic.audience_category}
                              </span>
                            )}
                            <span className="inline-flex items-center gap-1">
                              <Clock className="w-3 h-3" /> ~{topic.estimated_reading_minutes} min
                            </span>
                            <span className="inline-flex items-center gap-1">
                              <FileText className="w-3 h-3" /> {topic.resource_count} resource{topic.resource_count === 1 ? "" : "s"}
                            </span>
                            {topic.difficulty_level && (
                              <span className="px-1.5 py-0.2 bg-sap-surface border border-sap-border rounded text-[11px]">
                                {topic.difficulty_level}
                              </span>
                            )}
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center gap-2 shrink-0">
                        {topic.is_completed ? (
                          <span className="inline-flex items-center gap-1 text-xs font-medium text-sap-pass bg-green-50 border border-green-200 px-2 py-0.5 rounded">
                            <CheckCircle2 className="w-3 h-3" /> Completed
                          </span>
                        ) : (
                          <span className="text-xs text-sap-slate bg-sap-surface border border-sap-border px-2 py-0.5 rounded">
                            Pending
                          </span>
                        )}
                        {topic.quiz_status === "PASS" && (
                          <span className="text-xs font-semibold text-sap-pass bg-green-50 border border-green-200 px-2 py-0.5 rounded">
                            PASS ({topic.quiz_score_percentage}%)
                          </span>
                        )}
                        {topic.quiz_status === "FAIL" && (
                          <span className="text-xs font-semibold text-sap-fail bg-red-50 border border-red-200 px-2 py-0.5 rounded">
                            FAIL ({topic.quiz_score_percentage}%)
                          </span>
                        )}
                        <ChevronRight className="w-4 h-4 text-sap-slate" />
                      </div>
                    </Link>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </Layout>
  );
}
