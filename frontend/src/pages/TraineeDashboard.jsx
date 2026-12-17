import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ArrowRight, BookOpen, CheckCircle2, Clock } from "lucide-react";
import { apiRequest, formatDuration } from "../api";
import Layout from "../components/Layout";

export default function TraineeDashboard() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    apiRequest("/api/trainee/dashboard")
      .then(setData)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <Layout>
      {loading ? (
        <div className="text-sm text-sap-slate py-12 text-center">Loading your training dashboard...</div>
      ) : error ? (
        <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
      ) : (
        <div className="space-y-6">
          <div className="corp-card p-6">
            <div className="text-xs font-semibold tracking-widest uppercase text-sap-blue">
              WELCOME, {data.user.full_name}
            </div>
            <h1 className="text-2xl font-semibold text-sap-navy mt-1">MY TRAINING</h1>
            <p className="text-sm text-sap-slate mt-1">
              Select an assigned learning path below to continue your modules, review resources, and complete topic assessments.
            </p>
          </div>

          {data.tracks.length === 0 ? (
            <div className="corp-card p-8 text-center">
              <BookOpen className="w-8 h-8 text-sap-slate mx-auto mb-2" />
              <h2 className="text-base font-semibold text-sap-navy">No Training Tracks Assigned</h2>
              <p className="text-sm text-sap-slate mt-1">
                An administrator has not assigned a learning track to your account yet. Please contact your training coordinator.
              </p>
            </div>
          ) : (
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
              {data.tracks.map((track, idx) => (
                <div key={track.id} className="corp-card p-6 flex flex-col justify-between">
                  <div>
                    <div className="flex items-start justify-between gap-3">
                      <div>
                        <div className="flex flex-wrap items-center gap-1.5 mb-2">
                          <span className="inline-block text-[11px] font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-sap-blueLight text-sap-blue">
                            {track.slug === "track-2-sap-btp-clean-core" ? "Track 2" : "Track 1"}
                          </span>
                          <span
                            className={`inline-block text-[11px] font-semibold px-2.5 py-0.5 rounded border ${
                              track.slug === "track-2-sap-btp-clean-core"
                                ? "bg-indigo-50 border-indigo-200 text-indigo-800"
                                : "bg-teal-50 border-teal-200 text-teal-800"
                            }`}
                          >
                            {track.audience_label || (track.slug === "track-2-sap-btp-clean-core" ? "Technical / Development" : "Functional / AI Business")}
                          </span>
                        </div>
                        <h2 className="text-lg font-semibold text-sap-navy">{track.title}</h2>
                        {track.focus_description ? (
                          <p className="text-xs text-sap-slate mt-1 leading-relaxed">{track.focus_description}</p>
                        ) : track.subtitle ? (
                          <p className="text-xs text-sap-slate mt-0.5">{track.subtitle}</p>
                        ) : null}
                      </div>
                      <span className="text-xl font-bold text-sap-blue tabular-nums">
                        {track.completion_percentage}%
                      </span>
                    </div>

                    <div className="mt-4">
                      <div className="flex justify-between text-xs text-sap-slate mb-1.5">
                        <span>Progress: {track.completion_percentage}%</span>
                        <span>
                          Topics completed: {track.topics_completed}/{track.total_topics}
                        </span>
                      </div>
                      <div className="w-full h-2.5 bg-sap-surface rounded-full overflow-hidden border border-sap-border/60">
                        <div
                          className="h-full bg-sap-blue transition-all duration-300"
                          style={{ width: `${Math.min(100, track.completion_percentage)}%` }}
                        />
                      </div>
                    </div>

                    <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-5 pt-4 border-t border-sap-border text-xs">
                      <div>
                        <div className="text-sap-slate">Modules Completed</div>
                        <div className="font-semibold text-sap-navy mt-0.5 tabular-nums">
                          {track.modules_completed}/{track.total_modules}
                        </div>
                      </div>
                      <div>
                        <div className="text-sap-slate">Topics Pending</div>
                        <div className="font-semibold text-sap-navy mt-0.5 tabular-nums">
                          {track.topics_pending}
                        </div>
                      </div>
                      <div>
                        <div className="text-sap-slate">Assessment Status</div>
                        <div className="font-semibold text-sap-navy mt-0.5 flex items-center gap-1">
                          <CheckCircle2 className="w-3.5 h-3.5 text-sap-pass shrink-0" />
                          <span className="truncate">{track.overall_assessment_status}</span>
                        </div>
                      </div>
                      <div>
                        <div className="text-sap-slate">Active Reading</div>
                        <div className="font-semibold text-sap-navy mt-0.5 flex items-center gap-1 tabular-nums">
                          <Clock className="w-3.5 h-3.5 text-sap-slate shrink-0" />
                          {formatDuration(track.total_active_reading_seconds)}
                        </div>
                      </div>
                    </div>
                  </div>

                  <div className="mt-6 flex justify-end">
                    <Link to={`/tracks/${track.id}`} className="corp-btn-primary">
                      Open Learning Path
                      <ArrowRight className="w-4 h-4" />
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </Layout>
  );
}
