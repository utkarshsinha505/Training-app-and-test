import React, { useEffect, useState } from "react";
import { Download, Search, ShieldAlert } from "lucide-react";
import { apiRequest, downloadCsv, formatDateTime } from "../../api";

export function AdminPerformanceTab({ tracks }) {
  const [rows, setRows] = useState([]);
  const [trackFilter, setTrackFilter] = useState("");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  async function loadReport() {
    setLoading(true);
    const params = new URLSearchParams();
    if (trackFilter) params.set("track_id", trackFilter);
    if (search) params.set("search", search);
    const qs = params.toString() ? `?${params.toString()}` : "";
    try {
      const data = await apiRequest(`/api/admin/reports/performance${qs}`);
      setRows(data);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadReport();
  }, [trackFilter]);

  function handleExport() {
    const params = new URLSearchParams();
    if (trackFilter) params.set("track_id", trackFilter);
    if (search) params.set("search", search);
    const qs = params.toString() ? `?${params.toString()}` : "";
    downloadCsv(`/api/admin/reports/performance/export${qs}`, "sap_training_performance_report.csv");
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search className="w-4 h-4 text-sap-slate absolute left-3 top-2.5" />
            <input
              placeholder="Search trainee..."
              className="corp-input !pl-9 w-56"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && loadReport()}
            />
          </div>
          <select
            className="corp-input w-64"
            value={trackFilter}
            onChange={(e) => setTrackFilter(e.target.value)}
          >
            <option value="">All Tracks</option>
            {tracks.map((t) => (
              <option key={t.id} value={t.id}>{t.title}</option>
            ))}
          </select>
          <button onClick={loadReport} className="corp-btn-secondary">Apply</button>
        </div>

        <button onClick={handleExport} className="corp-btn-primary">
          <Download className="w-4 h-4" /> Export CSV
        </button>
      </div>

      <div className="corp-card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="bg-sap-surface text-sap-slate border-b border-sap-border text-[11px] uppercase">
              <tr>
                <th className="py-3 px-3">Trainee</th>
                <th className="py-3 px-3">Assigned Track</th>
                <th className="py-3 px-3">Modules</th>
                <th className="py-3 px-3">Topics</th>
                <th className="py-3 px-3">Reading (Actual / Est)</th>
                <th className="py-3 px-3">Attempts</th>
                <th className="py-3 px-3">Latest / Best</th>
                <th className="py-3 px-3">Status</th>
                <th className="py-3 px-3">Last Activity</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-sap-border">
              {loading ? (
                <tr><td colSpan={9} className="py-8 text-center text-sap-slate">Loading report...</td></tr>
              ) : rows.length === 0 ? (
                <tr><td colSpan={9} className="py-8 text-center text-sap-slate">No trainee records found.</td></tr>
              ) : (
                rows.map((r, i) => (
                  <tr key={`${r.user_id}-${r.track_id || i}`} className="hover:bg-sap-surface/50">
                    <td className="py-2.5 px-3">
                      <div className="font-semibold text-sap-navy">{r.name}</div>
                      <div className="text-sap-slate">{r.email}</div>
                    </td>
                    <td className="py-2.5 px-3">{r.assigned_track}</td>
                    <td className="py-2.5 px-3 tabular-nums">{r.module_progress}</td>
                    <td className="py-2.5 px-3 tabular-nums">{r.topic_completion}</td>
                    <td className="py-2.5 px-3 tabular-nums">
                      {r.actual_reading_minutes}m / {r.estimated_reading_minutes}m
                    </td>
                    <td className="py-2.5 px-3 tabular-nums">{r.quiz_attempts}</td>
                    <td className="py-2.5 px-3 tabular-nums">
                      {r.latest_score !== null ? `${r.latest_score}% / ${r.best_score}%` : "—"}
                    </td>
                    <td className="py-2.5 px-3">
                      <span
                        className={`font-semibold px-2 py-0.5 rounded ${
                          r.pass_fail_status === "PASS"
                            ? "bg-green-50 text-sap-pass"
                            : r.pass_fail_status === "FAIL"
                            ? "bg-red-50 text-sap-fail"
                            : "bg-sap-surface text-sap-slate"
                        }`}
                      >
                        {r.pass_fail_status}
                      </span>
                    </td>
                    <td className="py-2.5 px-3 text-sap-slate">{formatDateTime(r.last_activity)}</td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export function AdminActivityTab() {
  const [logs, setLogs] = useState([]);
  const [filters, setFilters] = useState({
    search: "",
    event_type: "",
    severity: "",
    category: "",
    date_from: "",
    date_to: "",
  });
  const [loading, setLoading] = useState(true);

  async function loadLogs() {
    setLoading(true);
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v) params.set(k, v);
    });
    const qs = params.toString() ? `?${params.toString()}` : "";
    try {
      const data = await apiRequest(`/api/admin/activity-logs${qs}`);
      setLogs(data);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadLogs();
  }, []);

  function handleExport() {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v) params.set(k, v);
    });
    const qs = params.toString() ? `?${params.toString()}` : "";
    downloadCsv(`/api/admin/activity-logs/export${qs}`, "sap_training_activity_logs.csv");
  }

  return (
    <div className="space-y-4">
      <div className="bg-amber-50/70 border border-amber-200 rounded-md p-3.5 text-xs text-sap-navy flex items-start gap-2.5">
        <ShieldAlert className="w-4 h-4 text-amber-800 shrink-0 mt-0.5" />
        <div>
          <strong>Browser Monitoring Scope:</strong> Confirmed browser events (tab switch, blur, copy/paste, print,
          fullscreen exit, page reload) are clearly separated from suspicious indicators (browser-detectable screenshot
          shortcuts). Standard web browsers cannot reliably detect Windows Snipping Tool or OS-level capture tools, and
          activity events never automatically fail a trainee.
        </div>
      </div>

      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <input
            placeholder="Search user, event, details..."
            className="corp-input w-52"
            value={filters.search}
            onChange={(e) => setFilters({ ...filters, search: e.target.value })}
          />
          <select
            className="corp-input w-44"
            value={filters.event_type}
            onChange={(e) => setFilters({ ...filters, event_type: e.target.value })}
          >
            <option value="">All Event Types</option>
            <option value="tab_switch">Tab Switch</option>
            <option value="window_blur">Window Blur</option>
            <option value="copy_attempt">Copy Attempt</option>
            <option value="paste_attempt">Paste Attempt</option>
            <option value="right_click">Right Click</option>
            <option value="print_attempt">Print Attempt</option>
            <option value="fullscreen_exit">Fullscreen Exit</option>
            <option value="quiz_page_refresh">Quiz Page Refresh</option>
            <option value="navigation_away">Navigation Away</option>
            <option value="screenshot_shortcut_detected">Screenshot Shortcut Indicator</option>
          </select>
          <select
            className="corp-input w-36"
            value={filters.severity}
            onChange={(e) => setFilters({ ...filters, severity: e.target.value })}
          >
            <option value="">All Severities</option>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
          <input
            type="date"
            className="corp-input w-36"
            value={filters.date_from}
            onChange={(e) => setFilters({ ...filters, date_from: e.target.value })}
          />
          <input
            type="date"
            className="corp-input w-36"
            value={filters.date_to}
            onChange={(e) => setFilters({ ...filters, date_to: e.target.value })}
          />
          <button onClick={loadLogs} className="corp-btn-secondary">Filter</button>
        </div>

        <button onClick={handleExport} className="corp-btn-primary">
          <Download className="w-4 h-4" /> Export CSV
        </button>
      </div>

      <div className="corp-card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="bg-sap-surface text-sap-slate border-b border-sap-border text-[11px] uppercase">
              <tr>
                <th className="py-3 px-3">Timestamp</th>
                <th className="py-3 px-3">User</th>
                <th className="py-3 px-3">Event</th>
                <th className="py-3 px-3">Classification</th>
                <th className="py-3 px-3">Severity</th>
                <th className="py-3 px-3">Context</th>
                <th className="py-3 px-3">Details</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-sap-border">
              {loading ? (
                <tr><td colSpan={7} className="py-8 text-center text-sap-slate">Loading activity logs...</td></tr>
              ) : logs.length === 0 ? (
                <tr><td colSpan={7} className="py-8 text-center text-sap-slate">No activity events recorded.</td></tr>
              ) : (
                logs.map((al) => (
                  <tr key={al.id} className="hover:bg-sap-surface/50">
                    <td className="py-2.5 px-3 text-sap-slate whitespace-nowrap">{formatDateTime(al.created_at)}</td>
                    <td className="py-2.5 px-3">
                      <div className="font-semibold text-sap-navy">{al.user_name}</div>
                      <div className="text-sap-slate">{al.user_email}</div>
                    </td>
                    <td className="py-2.5 px-3 font-mono text-sap-navy">{al.event_type}</td>
                    <td className="py-2.5 px-3">
                      <span
                        className={`px-2 py-0.5 rounded text-[11px] ${
                          al.category === "suspicious_indicator"
                            ? "bg-amber-50 text-amber-800 border border-amber-200"
                            : "bg-sap-surface text-sap-slate border border-sap-border"
                        }`}
                      >
                        {al.category === "suspicious_indicator" ? "Suspicious Indicator" : "Confirmed Browser Event"}
                      </span>
                    </td>
                    <td className="py-2.5 px-3">
                      <span
                        className={`uppercase font-semibold px-2 py-0.5 rounded text-[11px] ${
                          al.severity === "high"
                            ? "bg-red-50 text-sap-fail"
                            : al.severity === "medium"
                            ? "bg-amber-50 text-sap-warn"
                            : "bg-sap-surface text-sap-slate"
                        }`}
                      >
                        {al.severity}
                      </span>
                    </td>
                    <td className="py-2.5 px-3 text-sap-slate">
                      {al.topic_label || al.track_title || "—"}
                    </td>
                    <td className="py-2.5 px-3 text-sap-slate max-w-xs truncate" title={al.details || ""}>
                      {al.details || "—"}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
