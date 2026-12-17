import React, { useEffect, useState } from "react";
import {
  CheckCircle2,
  Eye,
  KeyRound,
  Plus,
  Search,
  UserCheck,
  UserX,
  X,
} from "lucide-react";
import { apiRequest, formatDateTime, formatDuration } from "../../api";

export default function AdminUsersTab({ tracks }) {
  const [users, setUsers] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  // Create user modal
  const [showCreate, setShowCreate] = useState(false);
  const [createForm, setCreateForm] = useState({
    full_name: "",
    email: "",
    password: "",
    role: "trainee",
    track_ids: [],
  });

  // Edit / Assign / Reset modals
  const [editUser, setEditUser] = useState(null);
  const [resetUser, setResetUser] = useState(null);
  const [newPassword, setNewPassword] = useState("");
  const [perfData, setPerfData] = useState(null);
  const [perfLoading, setPerfLoading] = useState(false);

  async function loadUsers(q = search) {
    setLoading(true);
    try {
      const qs = q ? `?search=${encodeURIComponent(q)}` : "";
      const data = await apiRequest(`/api/admin/users${qs}`);
      setUsers(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadUsers("");
  }, []);

  function toggleTrackId(list, tid) {
    return list.includes(tid) ? list.filter((id) => id !== tid) : [...list, tid];
  }

  async function handleCreateUser(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest("/api/admin/users", {
        method: "POST",
        body: JSON.stringify(createForm),
      });
      setShowCreate(false);
      setCreateForm({ full_name: "", email: "", password: "", role: "trainee", track_ids: [] });
      setNotice("User account created successfully.");
      await loadUsers();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleSaveEdit(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest(`/api/admin/users/${editUser.id}`, {
        method: "PUT",
        body: JSON.stringify({
          full_name: editUser.full_name,
          email: editUser.email,
          role: editUser.role,
          is_active: editUser.is_active,
        }),
      });
      await apiRequest(`/api/admin/users/${editUser.id}/tracks`, {
        method: "PUT",
        body: JSON.stringify({ track_ids: editUser.track_ids }),
      });
      setEditUser(null);
      setNotice("User account and track assignments updated.");
      await loadUsers();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleToggleActive(u) {
    try {
      await apiRequest(`/api/admin/users/${u.id}`, {
        method: "PUT",
        body: JSON.stringify({ is_active: !u.is_active }),
      });
      setNotice(`Account ${u.is_active ? "disabled" : "enabled"} for ${u.email}.`);
      await loadUsers();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleResetPassword(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest(`/api/admin/users/${resetUser.id}/reset-password`, {
        method: "POST",
        body: JSON.stringify({ new_password: newPassword }),
      });
      setResetUser(null);
      setNewPassword("");
      setNotice("Password reset successfully.");
    } catch (err) {
      setError(err.message);
    }
  }

  async function openPerformance(userId) {
    setPerfLoading(true);
    setPerfData(null);
    try {
      const data = await apiRequest(`/api/admin/users/${userId}/performance`);
      setPerfData(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setPerfLoading(false);
    }
  }

  async function handleApproveRetake(userId, quizId) {
    try {
      await apiRequest(`/api/admin/users/${userId}/quizzes/${quizId}/approve-retake`, {
        method: "POST",
      });
      setNotice("Retake approved for trainee.");
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div className="flex items-center gap-2 flex-1 max-w-md">
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-sap-slate absolute left-3 top-2.5" />
            <input
              type="text"
              placeholder="Search users by name or email..."
              className="corp-input !pl-9"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && loadUsers(search)}
            />
          </div>
          <button onClick={() => loadUsers(search)} className="corp-btn-secondary">
            Filter
          </button>
        </div>

        <button onClick={() => setShowCreate(true)} className="corp-btn-primary">
          <Plus className="w-4 h-4" /> Create Account
        </button>
      </div>

      {notice && (
        <div className="text-xs bg-green-50 text-sap-pass border border-green-200 rounded px-3 py-2 flex justify-between">
          <span>{notice}</span>
          <button onClick={() => setNotice("")}><X className="w-3.5 h-3.5" /></button>
        </div>
      )}
      {error && (
        <div className="text-xs bg-red-50 text-sap-fail border border-red-200 rounded px-3 py-2">
          {error}
        </div>
      )}

      <div className="corp-card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-xs text-left">
            <thead className="bg-sap-surface text-sap-slate border-b border-sap-border uppercase tracking-wider text-[11px]">
              <tr>
                <th className="py-3 px-4">User</th>
                <th className="py-3 px-4">Role</th>
                <th className="py-3 px-4">Assigned Tracks</th>
                <th className="py-3 px-4">Status</th>
                <th className="py-3 px-4">Last Login</th>
                <th className="py-3 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-sap-border">
              {loading ? (
                <tr>
                  <td colSpan={6} className="py-8 text-center text-sap-slate">Loading users...</td>
                </tr>
              ) : users.length === 0 ? (
                <tr>
                  <td colSpan={6} className="py-8 text-center text-sap-slate">No users found.</td>
                </tr>
              ) : (
                users.map((u) => (
                  <tr key={u.id} className="hover:bg-sap-surface/50">
                    <td className="py-3 px-4">
                      <div className="font-semibold text-sap-navy">{u.full_name}</div>
                      <div className="text-sap-slate">{u.email}</div>
                    </td>
                    <td className="py-3 px-4 uppercase font-medium text-sap-slate">{u.role}</td>
                    <td className="py-3 px-4">
                      {u.assigned_tracks.length === 0 ? (
                        <span className="text-sap-slate italic">None</span>
                      ) : (
                        <div className="flex flex-wrap gap-1">
                          {u.assigned_tracks.map((t) => (
                            <span
                              key={t.id}
                              className="px-2 py-0.5 rounded bg-sap-blueLight text-sap-blue font-medium"
                            >
                              {t.title}
                            </span>
                          ))}
                        </div>
                      )}
                    </td>
                    <td className="py-3 px-4">
                      {u.is_active ? (
                        <span className="text-sap-pass bg-green-50 border border-green-200 px-2 py-0.5 rounded font-medium">
                          Active
                        </span>
                      ) : (
                        <span className="text-sap-fail bg-red-50 border border-red-200 px-2 py-0.5 rounded font-medium">
                          Disabled
                        </span>
                      )}
                    </td>
                    <td className="py-3 px-4 text-sap-slate">{formatDateTime(u.last_login_at)}</td>
                    <td className="py-3 px-4 text-right">
                      <div className="inline-flex items-center gap-1.5">
                        <button
                          onClick={() => openPerformance(u.id)}
                          className="corp-btn-secondary !px-2 !py-1 text-xs"
                          title="View Performance"
                        >
                          <Eye className="w-3.5 h-3.5" />
                        </button>
                        <button
                          onClick={() =>
                            setEditUser({
                              ...u,
                              track_ids: u.assigned_tracks.map((t) => t.id),
                            })
                          }
                          className="corp-btn-secondary !px-2.5 !py-1 text-xs"
                        >
                          Edit / Tracks
                        </button>
                        <button
                          onClick={() => {
                            setResetUser(u);
                            setNewPassword("");
                          }}
                          className="corp-btn-secondary !px-2 !py-1 text-xs"
                          title="Reset Password"
                        >
                          <KeyRound className="w-3.5 h-3.5" />
                        </button>
                        <button
                          onClick={() => handleToggleActive(u)}
                          className="corp-btn-secondary !px-2 !py-1 text-xs"
                          title={u.is_active ? "Disable Account" : "Enable Account"}
                        >
                          {u.is_active ? <UserX className="w-3.5 h-3.5 text-sap-fail" /> : <UserCheck className="w-3.5 h-3.5 text-sap-pass" />}
                        </button>
                      </div>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>

      {/* Create User Modal */}
      {showCreate && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-lg w-full p-6">
            <div className="flex justify-between items-center mb-4">
              <h3 className="text-base font-semibold text-sap-navy">Create User Account</h3>
              <button onClick={() => setShowCreate(false)}><X className="w-4 h-4" /></button>
            </div>
            <form onSubmit={handleCreateUser} className="space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">Full Name</label>
                  <input
                    required
                    className="corp-input"
                    value={createForm.full_name}
                    onChange={(e) => setCreateForm({ ...createForm, full_name: e.target.value })}
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">Role</label>
                  <select
                    className="corp-input"
                    value={createForm.role}
                    onChange={(e) => setCreateForm({ ...createForm, role: e.target.value })}
                  >
                    <option value="trainee">Trainee</option>
                    <option value="admin">Administrator</option>
                  </select>
                </div>
              </div>
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">Corporate Email</label>
                <input
                  type="email"
                  required
                  className="corp-input"
                  value={createForm.email}
                  onChange={(e) => setCreateForm({ ...createForm, email: e.target.value })}
                />
              </div>
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">Initial Password (min 8 chars)</label>
                <input
                  type="password"
                  required
                  minLength={8}
                  className="corp-input"
                  value={createForm.password}
                  onChange={(e) => setCreateForm({ ...createForm, password: e.target.value })}
                />
              </div>
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1.5">Assign Learning Tracks</label>
                <div className="space-y-2">
                  {tracks.map((t) => (
                    <label key={t.id} className="flex items-center gap-2 text-xs text-sap-navy">
                      <input
                        type="checkbox"
                        checked={createForm.track_ids.includes(t.id)}
                        onChange={() =>
                          setCreateForm({
                            ...createForm,
                            track_ids: toggleTrackId(createForm.track_ids, t.id),
                          })
                        }
                      />
                      <span>
                        {t.title} ({t.total_topics} topics) —{" "}
                        <span className="text-sap-slate">{t.audience_label || "Functional & Technical"}</span>
                      </span>
                    </label>
                  ))}
                </div>
              </div>
              <div className="flex justify-end gap-2 pt-2">
                <button type="button" onClick={() => setShowCreate(false)} className="corp-btn-secondary">
                  Cancel
                </button>
                <button type="submit" className="corp-btn-primary">Create User</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Edit User & Assign Tracks Modal */}
      {editUser && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-lg w-full p-6">
            <div className="flex justify-between items-center mb-4">
              <h3 className="text-base font-semibold text-sap-navy">Edit User &amp; Track Assignments</h3>
              <button onClick={() => setEditUser(null)}><X className="w-4 h-4" /></button>
            </div>
            <form onSubmit={handleSaveEdit} className="space-y-4">
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">Full Name</label>
                <input
                  required
                  className="corp-input"
                  value={editUser.full_name}
                  onChange={(e) => setEditUser({ ...editUser, full_name: e.target.value })}
                />
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">Email</label>
                  <input
                    type="email"
                    required
                    className="corp-input"
                    value={editUser.email}
                    onChange={(e) => setEditUser({ ...editUser, email: e.target.value })}
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">Role</label>
                  <select
                    className="corp-input"
                    value={editUser.role}
                    onChange={(e) => setEditUser({ ...editUser, role: e.target.value })}
                  >
                    <option value="trainee">Trainee</option>
                    <option value="admin">Administrator</option>
                  </select>
                </div>
              </div>
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1.5">Assigned Learning Tracks</label>
                <div className="space-y-2">
                  {tracks.map((t) => (
                    <label key={t.id} className="flex items-center gap-2 text-xs text-sap-navy">
                      <input
                        type="checkbox"
                        checked={editUser.track_ids.includes(t.id)}
                        onChange={() =>
                          setEditUser({
                            ...editUser,
                            track_ids: toggleTrackId(editUser.track_ids, t.id),
                          })
                        }
                      />
                      <span>
                        {t.title} —{" "}
                        <span className="text-sap-slate">{t.audience_label || "Functional & Technical"}</span>
                      </span>
                    </label>
                  ))}
                </div>
              </div>
              <div className="flex justify-end gap-2 pt-2">
                <button type="button" onClick={() => setEditUser(null)} className="corp-btn-secondary">Cancel</button>
                <button type="submit" className="corp-btn-primary">Save Changes</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Reset Password Modal */}
      {resetUser && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-md w-full p-6">
            <div className="flex justify-between items-center mb-4">
              <h3 className="text-base font-semibold text-sap-navy">Reset Password — {resetUser.full_name}</h3>
              <button onClick={() => setResetUser(null)}><X className="w-4 h-4" /></button>
            </div>
            <form onSubmit={handleResetPassword} className="space-y-4">
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">New Password (min 8 chars)</label>
                <input
                  type="password"
                  required
                  minLength={8}
                  className="corp-input"
                  value={newPassword}
                  onChange={(e) => setNewPassword(e.target.value)}
                />
              </div>
              <div className="flex justify-end gap-2">
                <button type="button" onClick={() => setResetUser(null)} className="corp-btn-secondary">Cancel</button>
                <button type="submit" className="corp-btn-primary">Reset Password</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Individual Performance Modal */}
      {(perfLoading || perfData) && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-4xl w-full max-h-[85vh] overflow-y-auto p-6">
            <div className="flex justify-between items-center mb-4">
              <div>
                <h3 className="text-base font-semibold text-sap-navy">
                  Individual Performance {perfData ? `— ${perfData.user.full_name}` : ""}
                </h3>
                {perfData && <p className="text-xs text-sap-slate">{perfData.user.email}</p>}
              </div>
              <button onClick={() => setPerfData(null)}><X className="w-4 h-4" /></button>
            </div>

            {perfLoading ? (
              <div className="py-8 text-center text-sm text-sap-slate">Loading performance profile...</div>
            ) : (
              <div className="space-y-5">
                {perfData.tracks.length === 0 ? (
                  <p className="text-xs text-sap-slate">No tracks assigned to this user.</p>
                ) : (
                  perfData.tracks.map((tr) => (
                    <div key={tr.track_id} className="space-y-2">
                      <h4 className="text-sm font-semibold text-sap-navy">{tr.track_title}</h4>
                      <div className="overflow-x-auto border border-sap-border rounded">
                        <table className="w-full text-xs text-left">
                          <thead className="bg-sap-surface text-sap-slate border-b border-sap-border">
                            <tr>
                              <th className="py-2 px-3">Topic</th>
                              <th className="py-2 px-3">Completed</th>
                              <th className="py-2 px-3">Reading Time</th>
                              <th className="py-2 px-3">Quiz Status</th>
                              <th className="py-2 px-3">Best / Latest</th>
                              <th className="py-2 px-3 text-right">Retake</th>
                            </tr>
                          </thead>
                          <tbody className="divide-y divide-sap-border/60">
                            {tr.topics.map((tp) => (
                              <tr key={tp.topic_id}>
                                <td className="py-2 px-3 font-medium">
                                  {tp.topic_code} — {tp.topic_title}
                                </td>
                                <td className="py-2 px-3">
                                  {tp.is_completed ? (
                                    <span className="text-sap-pass inline-flex items-center gap-1">
                                      <CheckCircle2 className="w-3.5 h-3.5" /> Yes
                                    </span>
                                  ) : (
                                    <span className="text-sap-slate">No</span>
                                  )}
                                </td>
                                <td className="py-2 px-3 tabular-nums">
                                  {formatDuration(tp.actual_reading_seconds)} / ~{tp.estimated_reading_minutes}m
                                </td>
                                <td className="py-2 px-3 font-semibold">
                                  <span
                                    className={
                                      tp.quiz_status === "PASS"
                                        ? "text-sap-pass"
                                        : tp.quiz_status === "FAIL"
                                        ? "text-sap-fail"
                                        : "text-sap-slate"
                                    }
                                  >
                                    {tp.quiz_status} ({tp.quiz_attempts_count})
                                  </span>
                                </td>
                                <td className="py-2 px-3 tabular-nums">
                                  {tp.best_score !== null ? `${tp.best_score}% / ${tp.latest_score}%` : "—"}
                                </td>
                                <td className="py-2 px-3 text-right">
                                  {tp.quiz_id && (
                                    <button
                                      onClick={() => handleApproveRetake(perfData.user.id, tp.quiz_id)}
                                      className="text-sap-blue hover:underline font-medium"
                                    >
                                      Approve Retake
                                    </button>
                                  )}
                                </td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </div>
                  ))
                )}

                {perfData.activity_logs.length > 0 && (
                  <div>
                    <h4 className="text-sm font-semibold text-sap-navy mb-2">Recent Activity Events</h4>
                    <div className="space-y-1.5 max-h-48 overflow-y-auto">
                      {perfData.activity_logs.map((al) => (
                        <div key={al.id} className="text-xs border border-sap-border rounded px-3 py-2 flex justify-between gap-2">
                          <div>
                            <span className="font-semibold text-sap-navy">{al.event_type}</span>{" "}
                            <span className="text-sap-slate">({al.category} · {al.severity})</span>
                            {al.details && <div className="text-sap-slate mt-0.5">{al.details}</div>}
                          </div>
                          <span className="text-sap-slate shrink-0">{formatDateTime(al.created_at)}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
