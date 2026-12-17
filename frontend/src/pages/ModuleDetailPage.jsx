import React, { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft, CheckCircle2, Clock, ExternalLink, FileText, ArrowRight } from "lucide-react";
import { apiRequest } from "../api";
import Layout from "../components/Layout";

export default function ModuleDetailPage() {
  const { moduleId } = useParams();
  const [mod, setMod] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    setLoading(true);
    apiRequest(`/api/trainee/modules/${moduleId}`)
      .then(setMod)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [moduleId]);

  return (
    <Layout>
      {loading ? (
        <div className="text-sm text-sap-slate py-12 text-center">Loading module...</div>
      ) : error ? (
        <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
      ) : (
        <div className="space-y-5">
          <div className="flex items-center gap-2 text-xs text-sap-slate">
            <Link to="/dashboard" className="text-sap-blue hover:underline">My Training</Link>
            <span>/</span>
            <Link to={`/tracks/${mod.track_id}`} className="text-sap-blue hover:underline">{mod.track_title}</Link>
            <span>/</span>
            <span className="text-sap-navy font-medium">{mod.title}</span>
          </div>

          <div className="corp-card p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div>
              <h1 className="text-xl font-semibold text-sap-navy">{mod.title}</h1>
              <p className="text-xs text-sap-slate mt-1">
                {mod.completed_topics} of {mod.total_topics} topics completed in this module.
              </p>
            </div>
            <Link to={`/tracks/${mod.track_id}`} className="corp-btn-secondary !py-1.5 text-xs">
              <ArrowLeft className="w-3.5 h-3.5" />
              All Modules
            </Link>
          </div>

          <div className="space-y-3">
            {mod.topics.map((topic) => (
              <div key={topic.id} className="corp-card p-5">
                <div className="flex flex-col md:flex-row md:items-start justify-between gap-4">
                  <div className="space-y-1.5 flex-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-xs font-mono font-semibold px-2 py-0.5 rounded bg-sap-blueLight text-sap-blue">
                        Topic {topic.topic_code}
                      </span>
                      {topic.audience_category && (
                        <span
                          className={`text-xs font-medium px-2 py-0.5 rounded border ${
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
                      {topic.target_audience && (
                        <span className="text-xs text-sap-slate">Audience: {topic.target_audience}</span>
                      )}
                    </div>

                    <h2 className="text-base font-semibold text-sap-navy">{topic.title}</h2>
                    {topic.short_description && (
                      <p className="text-sm text-sap-slate leading-relaxed">{topic.short_description}</p>
                    )}

                    <div className="flex flex-wrap items-center gap-4 pt-1 text-xs text-sap-slate">
                      <span className="inline-flex items-center gap-1">
                        <Clock className="w-3.5 h-3.5" />
                        Estimated reading time: {topic.estimated_reading_minutes} min
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <FileText className="w-3.5 h-3.5" />
                        {topic.resources.length} learning resource{topic.resources.length === 1 ? "" : "s"}
                      </span>
                    </div>

                    {topic.resources.length > 0 && (
                      <div className="pt-2 flex flex-wrap gap-2">
                        {topic.resources.map((res) =>
                          res.url ? (
                            <a
                              key={res.id}
                              href={res.url}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="inline-flex items-center gap-1 text-xs text-sap-blue bg-sap-blueLight/70 hover:bg-sap-blueLight px-2.5 py-1 rounded border border-sap-blue/20"
                            >
                              {res.title}
                              <ExternalLink className="w-3 h-3" />
                            </a>
                          ) : (
                            <span
                              key={res.id}
                              className="inline-flex items-center gap-1 text-xs text-sap-slate bg-sap-surface px-2.5 py-1 rounded border border-sap-border"
                            >
                              {res.title} {res.resource_format ? `(${res.resource_format})` : ""}
                            </span>
                          )
                        )}
                      </div>
                    )}
                  </div>

                  <div className="flex flex-row md:flex-col items-center md:items-end gap-2 shrink-0">
                    <div className="flex items-center gap-2">
                      {topic.is_completed ? (
                        <span className="inline-flex items-center gap-1 text-xs font-medium text-sap-pass bg-green-50 border border-green-200 px-2.5 py-1 rounded">
                          <CheckCircle2 className="w-3.5 h-3.5" /> Completed
                        </span>
                      ) : (
                        <span className="text-xs text-sap-slate bg-sap-surface border border-sap-border px-2.5 py-1 rounded">
                          Pending
                        </span>
                      )}
                      {topic.quiz_status === "PASS" && (
                        <span className="text-xs font-semibold text-sap-pass bg-green-50 border border-green-200 px-2 py-1 rounded">
                          PASS {topic.quiz_score_percentage}%
                        </span>
                      )}
                      {topic.quiz_status === "FAIL" && (
                        <span className="text-xs font-semibold text-sap-fail bg-red-50 border border-red-200 px-2 py-1 rounded">
                          FAIL {topic.quiz_score_percentage}%
                        </span>
                      )}
                    </div>
                    <Link to={`/topics/${topic.id}`} className="corp-btn-primary !py-1.5 text-xs">
                      Open Topic
                      <ArrowRight className="w-3.5 h-3.5" />
                    </Link>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </Layout>
  );
}
