import React, { useEffect, useState } from "react";
import {
  Activity,
  BarChart3,
  BookOpen,
  FileSpreadsheet,
  History,
  LayoutDashboard,
  Users,
} from "lucide-react";
import { apiRequest, formatDateTime } from "../api";
import Layout from "../components/Layout";
import AdminUsersTab from "../components/admin/AdminUsersTab";
import AdminCurriculumTab from "../components/admin/AdminCurriculumTab";
import { AdminActivityTab, AdminPerformanceTab } from "../components/admin/AdminReportsTab";

export default function AdminDashboard() {
  const [tab, setTab] = useState("overview");
  const [overview, setOverview] = useState(null);
  const [tracks, setTracks] = useState([]);
  const [auditLogs, setAuditLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadCore() {
    setLoading(true);
    setError("");
    try {
      const [ov, tr] = await Promise.all([
        apiRequest("/api/admin/overview"),
        apiRequest("/api/admin/tracks"),
      ]);
      setOverview(ov);
      setTracks(tr);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadCore();
  }, []);

  useEffect(() => {
    if (tab === "audit") {
      apiRequest("/api/admin/audit-logs").then(setAuditLogs).catch(() => {});
    }
  }, [tab]);

  const tabs = [
    { key: "overview", label: "Overview", icon: LayoutDashboard },
    { key: "users", label: "User Management", icon: Users },
    { key: "curriculum", label: "Tracks & Question Banks", icon: BookOpen },
    { key: "reports", label: "Performance Reports", icon: FileSpreadsheet },
    { key: "activity", label: "Activity Monitoring", icon: Activity },
    { key: "audit", label: "Audit Logs", icon: History },
  ];

  return (
    <Layout>
      <div className="space-y-5">
        <div className="corp-card p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div className="text-xs font-semibold uppercase tracking-wider text-sap-blue">
              Administration
            </div>
            <h1 className="text-xl font-semibold text-sap-navy">
              SAP Training &amp; Assessment Admin Portal
            </h1>
          </div>
          <div className="flex flex-wrap gap-1.5">
            {tabs.map((t) => {
              const Icon = t.icon;
              return (
                <button
                  key={t.key}
                  onClick={() => setTab(t.key)}
                  className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold transition-colors ${
                    tab === t.key
                      ? "bg-sap-blue text-white"
                      : "bg-sap-surface text-sap-navy hover:bg-sap-border/40"
                  }`}
                >
                  <Icon className="w-3.5 h-3.5" />
                  {t.label}
                </button>
              );
            })}
          </div>
        </div>

        {loading ? (
          <div className="text-sm text-sap-slate py-12 text-center">Loading administration data...</div>
        ) : error ? (
          <div className="corp-card p-6 text-sm text-sap-fail">{error}</div>
        ) : (
          <>
            {tab === "overview" && overview && (
              <div className="space-y-5">
                <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4">
                  {[
                    { label: "Total Users", value: overview.total_users, sub: `${overview.active_users} active` },
                    { label: "Track 1 Participants", value: overview.track1_participants, sub: "SAP Joule · Functional / AI Business" },
                    { label: "Track 2 Participants", value: overview.track2_participants, sub: "BTP & Clean Core · Technical / Development" },
                    { label: "Training Completion", value: `${overview.training_completion_percentage}%`, sub: `${overview.completed_topics_count} done · ${overview.pending_topics_count} pending` },
                    { label: "Quiz Pass Rate", value: `${overview.quiz_pass_rate}%`, sub: `Fail rate: ${overview.quiz_failure_rate}% (${overview.total_graded_attempts} graded)` },
                  ].map((kpi) => (
                    <div key={kpi.label} className="corp-card p-4">
                      <div className="text-[11px] font-semibold uppercase tracking-wider text-sap-slate">
                        {kpi.label}
                      </div>
                      <div className="text-2xl font-bold text-sap-navy mt-1 tabular-nums">{kpi.value}</div>
                      <div className="text-xs text-sap-slate mt-1">{kpi.sub}</div>
                    </div>
                  ))}
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div className="corp-card p-5">
                    <div className="text-xs font-semibold uppercase tracking-wider text-sap-slate mb-2 flex items-center gap-1.5">
                      <BarChart3 className="w-4 h-4 text-sap-blue" /> Curriculum Inventory
                    </div>
                    <div className="space-y-2.5">
                      {tracks.map((tr) => (
                        <div key={tr.id} className="flex justify-between text-xs border-b border-sap-border/60 pb-2 last:border-0">
                          <div>
                            <div className="font-semibold text-sap-navy">{tr.title}</div>
                            <div className="text-sap-slate">
                              {tr.total_modules} modules · {tr.audience_label || "Functional & Technical"}
                            </div>
                          </div>
                          <span className="font-bold text-sap-blue tabular-nums">{tr.total_topics} topics</span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="corp-card p-5">
                    <div className="text-xs font-semibold uppercase tracking-wider text-sap-slate mb-2">
                      Reading Time Analytics
                    </div>
                    <div className="text-2xl font-bold text-sap-navy tabular-nums">
                      {overview.total_active_reading_minutes} min
                    </div>
                    <p className="text-xs text-sap-slate mt-1">
                      Total verified active reading duration recorded across all trainees (excluding idle time).
                    </p>
                  </div>

                  <div className="corp-card p-5">
                    <div className="text-xs font-semibold uppercase tracking-wider text-sap-slate mb-2">
                      Activity Monitoring
                    </div>
                    <div className="text-2xl font-bold text-sap-navy tabular-nums">
                      {overview.suspicious_activity_events}
                    </div>
                    <p className="text-xs text-sap-slate mt-1">
                      Total logged quiz monitoring events ({overview.high_severity_events} high severity).
                    </p>
                  </div>
                </div>
              </div>
            )}

            {tab === "users" && <AdminUsersTab tracks={tracks} />}
            {tab === "curriculum" && <AdminCurriculumTab tracks={tracks} onRefresh={loadCore} />}
            {tab === "reports" && <AdminPerformanceTab tracks={tracks} />}
            {tab === "activity" && <AdminActivityTab />}

            {tab === "audit" && (
              <div className="corp-card overflow-hidden">
                <div className="overflow-x-auto">
                  <table className="w-full text-xs text-left">
                    <thead className="bg-sap-surface text-sap-slate border-b border-sap-border text-[11px] uppercase">
                      <tr>
                        <th className="py-3 px-4">Timestamp</th>
                        <th className="py-3 px-4">Admin</th>
                        <th className="py-3 px-4">Action</th>
                        <th className="py-3 px-4">Target</th>
                        <th className="py-3 px-4">Details</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-sap-border">
                      {auditLogs.length === 0 ? (
                        <tr><td colSpan={5} className="py-8 text-center text-sap-slate">No audit entries yet.</td></tr>
                      ) : (
                        auditLogs.map((l) => (
                          <tr key={l.id}>
                            <td className="py-2.5 px-4 text-sap-slate whitespace-nowrap">{formatDateTime(l.created_at)}</td>
                            <td className="py-2.5 px-4 font-medium">{l.admin_email}</td>
                            <td className="py-2.5 px-4 font-mono text-sap-blue">{l.action}</td>
                            <td className="py-2.5 px-4">{l.target_type} #{l.target_id}</td>
                            <td className="py-2.5 px-4 text-sap-slate">{l.details}</td>
                          </tr>
                        ))
                      )}
                    </tbody>
                  </table>
                </div>
              </div>
            )}
          </>
        )}
      </div>
    </Layout>
  );
}
