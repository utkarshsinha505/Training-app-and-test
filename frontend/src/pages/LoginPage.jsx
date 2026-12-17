import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Lock, Mail } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    setSubmitting(true);
    try {
      const user = await login(email.trim(), password);
      navigate(user.role === "admin" ? "/admin" : "/dashboard", { replace: true });
    } catch (err) {
      setError(err.message || "Authentication failed.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="min-h-screen bg-sap-surface flex items-center justify-center p-4">
      <div className="w-full max-w-md corp-card p-8">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-10 h-10 rounded bg-sap-blue text-white flex items-center justify-center font-bold text-sm">
            SAP
          </div>
          <div>
            <h1 className="text-lg font-semibold text-sap-navy leading-tight">
              SAP Training &amp; Assessment Portal
            </h1>
            <p className="text-xs text-sap-slate">
              Track 1: Functional / AI Business · Track 2: Technical / Development
            </p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-xs font-semibold text-sap-navy mb-1.5">
              Corporate Email
            </label>
            <div className="relative">
              <Mail className="w-4 h-4 text-sap-slate absolute left-3 top-2.5" />
              <input
                type="email"
                required
                autoComplete="email"
                placeholder="name@company.com"
                className="corp-input !pl-9"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-sap-navy mb-1.5">
              Password
            </label>
            <div className="relative">
              <Lock className="w-4 h-4 text-sap-slate absolute left-3 top-2.5" />
              <input
                type="password"
                required
                autoComplete="current-password"
                placeholder="Enter your password"
                className="corp-input !pl-9"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
            </div>
          </div>

          {error && (
            <div className="text-xs text-sap-fail bg-red-50 border border-red-200 rounded px-3 py-2">
              {error}
            </div>
          )}

          <button type="submit" disabled={submitting} className="corp-btn-primary w-full !py-2.5">
            {submitting ? "Signing in..." : "Sign In"}
          </button>
        </form>

        <div className="mt-6 pt-4 border-t border-sap-border text-xs text-sap-slate">
          Individual trainee credentials are provisioned by your training administrator. Contact your
          SAP Enablement Lead if you need track access or a password reset.
        </div>
      </div>
    </div>
  );
}
