import React, { useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { BookOpen, KeyRound, LogOut, ShieldCheck, X } from "lucide-react";
import { apiRequest } from "../api";
import { useAuth } from "../context/AuthContext";

export default function Layout({ children }) {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [showPwdModal, setShowPwdModal] = useState(false);
  const [pwdForm, setPwdForm] = useState({ current_password: "", new_password: "" });
  const [pwdMsg, setPwdMsg] = useState({ type: "", text: "" });

  function handleLogout() {
    logout();
    navigate("/login");
  }

  async function handleChangePassword(e) {
    e.preventDefault();
    setPwdMsg({ type: "", text: "" });
    try {
      await apiRequest("/api/auth/change-password", {
        method: "POST",
        body: JSON.stringify(pwdForm),
      });
      setPwdMsg({ type: "ok", text: "Password updated successfully." });
      setPwdForm({ current_password: "", new_password: "" });
    } catch (err) {
      setPwdMsg({ type: "err", text: err.message });
    }
  }

  const isAdmin = user?.role === "admin";

  return (
    <div className="min-h-screen flex flex-col bg-sap-surface">
      <header className="bg-white border-b border-sap-border sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-14 flex items-center justify-between gap-4">
          <div className="flex items-center gap-6 min-w-0">
            <Link
              to={isAdmin ? "/admin" : "/dashboard"}
              className="flex items-center gap-2.5 text-sap-navy font-semibold tracking-tight truncate"
            >
              <span className="w-8 h-8 rounded bg-sap-blue text-white flex items-center justify-center text-xs font-bold shrink-0">
                SAP
              </span>
              <span className="text-sm sm:text-base truncate">
                Training &amp; Assessment Portal
              </span>
            </Link>

            <nav className="hidden md:flex items-center gap-1">
              {isAdmin && (
                <Link
                  to="/admin"
                  className={`px-3 py-1.5 rounded-md text-sm font-medium flex items-center gap-1.5 ${
                    location.pathname.startsWith("/admin")
                      ? "bg-sap-blueLight text-sap-blue"
                      : "text-sap-slate hover:text-sap-navy hover:bg-sap-surface"
                  }`}
                >
                  <ShieldCheck className="w-4 h-4" />
                  Admin Portal
                </Link>
              )}
              <Link
                to="/dashboard"
                className={`px-3 py-1.5 rounded-md text-sm font-medium flex items-center gap-1.5 ${
                  !location.pathname.startsWith("/admin")
                    ? "bg-sap-blueLight text-sap-blue"
                    : "text-sap-slate hover:text-sap-navy hover:bg-sap-surface"
                }`}
              >
                <BookOpen className="w-4 h-4" />
                My Training
              </Link>
            </nav>
          </div>

          <div className="flex items-center gap-3 shrink-0">
            <div className="hidden sm:block text-right">
              <div className="text-xs font-semibold text-sap-navy leading-tight">
                {user?.full_name}
              </div>
              <div className="text-[11px] text-sap-slate uppercase tracking-wider">
                {user?.role}
              </div>
            </div>

            {isAdmin && (
              <Link
                to={location.pathname.startsWith("/admin") ? "/dashboard" : "/admin"}
                className="md:hidden corp-btn-secondary !px-2.5 !py-1.5 text-xs"
              >
                {location.pathname.startsWith("/admin") ? "Trainee" : "Admin"}
              </Link>
            )}

            <button
              onClick={() => {
                setPwdMsg({ type: "", text: "" });
                setShowPwdModal(true);
              }}
              title="Change Password"
              className="p-2 text-sap-slate hover:text-sap-navy hover:bg-sap-surface rounded-md"
            >
              <KeyRound className="w-4 h-4" />
            </button>

            <button
              onClick={handleLogout}
              className="corp-btn-secondary !px-3 !py-1.5 text-xs"
            >
              <LogOut className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Sign Out</span>
            </button>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6">
        {children}
      </main>

      <footer className="border-t border-sap-border bg-white py-3 px-4 text-center text-xs text-sap-slate">
        Internal SAP Training &amp; Assessment Portal — SAP Joule &amp; SAP BTP / Clean Core Curriculum
      </footer>

      {showPwdModal && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-md w-full p-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-base font-semibold text-sap-navy">Change Password</h3>
              <button onClick={() => setShowPwdModal(false)} className="text-sap-slate hover:text-sap-navy">
                <X className="w-4 h-4" />
              </button>
            </div>
            <form onSubmit={handleChangePassword} className="space-y-4">
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">Current Password</label>
                <input
                  type="password"
                  required
                  className="corp-input"
                  value={pwdForm.current_password}
                  onChange={(e) => setPwdForm({ ...pwdForm, current_password: e.target.value })}
                />
              </div>
              <div>
                <label className="block text-xs font-medium text-sap-slate mb-1">New Password (min 8 chars)</label>
                <input
                  type="password"
                  required
                  minLength={8}
                  className="corp-input"
                  value={pwdForm.new_password}
                  onChange={(e) => setPwdForm({ ...pwdForm, new_password: e.target.value })}
                />
              </div>
              {pwdMsg.text && (
                <div
                  className={`text-xs px-3 py-2 rounded ${
                    pwdMsg.type === "ok"
                      ? "bg-green-50 text-sap-pass border border-green-200"
                      : "bg-red-50 text-sap-fail border border-red-200"
                  }`}
                >
                  {pwdMsg.text}
                </div>
              )}
              <div className="flex justify-end gap-2">
                <button type="button" onClick={() => setShowPwdModal(false)} className="corp-btn-secondary">
                  Close
                </button>
                <button type="submit" className="corp-btn-primary">
                  Update Password
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
