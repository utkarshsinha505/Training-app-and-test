import React, { useState } from "react";
import {
  BookOpen,
  ClipboardList,
  ExternalLink,
  Plus,
  Save,
  Trash2,
  Upload,
  X,
} from "lucide-react";
import { apiRequest } from "../../api";

export default function AdminCurriculumTab({ tracks, onRefresh }) {
  const [selectedTrackIdx, setSelectedTrackIdx] = useState(0);
  const [selectedTopic, setSelectedTopic] = useState(null);
  const [topicTab, setTopicTab] = useState("content"); // content | resources | quiz | questions
  const [questions, setQuestions] = useState([]);
  const [qLoading, setQLoading] = useState(false);

  const [contentForm, setContentForm] = useState({
    learning_content: "",
    manual_estimated_minutes: 10,
  });
  const [resForm, setResForm] = useState({ title: "", resource_format: "External Link", url: "" });
  const [quizForm, setQuizForm] = useState({
    time_limit_minutes: 15,
    passing_percentage: 60,
    max_attempts: 3,
    cooldown_minutes: 0,
    require_admin_approval: false,
    scoring_policy: "highest",
  });
  const [newQForm, setNewQForm] = useState({
    difficulty_level: "Intermediate",
    question_text: "",
    explanation: "",
    optA: "",
    optB: "",
    optC: "",
    optD: "",
    correct: "A",
  });
  const [bulkJson, setBulkJson] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");

  const activeTrack = tracks[selectedTrackIdx] || null;

  function openTopicEditor(topic) {
    setSelectedTopic(topic);
    setTopicTab("content");
    setNotice("");
    setError("");
    setContentForm({
      learning_content: topic.learning_content || "",
      manual_estimated_minutes: topic.manual_estimated_minutes || topic.estimated_reading_minutes || 10,
    });
    if (topic.quiz) {
      setQuizForm({
        time_limit_minutes: topic.quiz.time_limit_minutes,
        passing_percentage: topic.quiz.passing_percentage,
        max_attempts: topic.quiz.max_attempts,
        cooldown_minutes: topic.quiz.cooldown_minutes,
        require_admin_approval: topic.quiz.require_admin_approval,
        scoring_policy: topic.quiz.scoring_policy,
      });
      loadQuestions(topic.quiz.id);
    }
  }

  async function loadQuestions(quizId) {
    setQLoading(true);
    try {
      const data = await apiRequest(`/api/admin/quizzes/${quizId}/questions`);
      setQuestions(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setQLoading(false);
    }
  }

  async function handleCsvUpload(e) {
    const file = e.target.files?.[0];
    if (!file) return;
    setError("");
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res = await apiRequest("/api/admin/import-csv", { method: "POST", body: fd });
      setNotice(`Imported ${res.track_title}: ${res.modules_imported} modules, ${res.topics_imported} topics.`);
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
    e.target.value = "";
  }

  async function handleSaveContent(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest(`/api/admin/topics/${selectedTopic.id}`, {
        method: "PUT",
        body: JSON.stringify({
          learning_content: contentForm.learning_content,
          manual_estimated_minutes: Number(contentForm.manual_estimated_minutes),
        }),
      });
      setNotice("Topic learning content and reading duration saved.");
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleUploadContentFile(e) {
    const file = e.target.files?.[0];
    if (!file) return;
    setError("");
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res = await apiRequest(`/api/admin/topics/${selectedTopic.id}/upload-content`, {
        method: "POST",
        body: fd,
      });
      setNotice(`Uploaded file (${res.computed_word_count} words, ~${res.estimated_reading_minutes} min).`);
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
    e.target.value = "";
  }

  async function handleAddResource(e) {
    e.preventDefault();
    setError("");
    try {
      const added = await apiRequest(`/api/admin/topics/${selectedTopic.id}/resources`, {
        method: "POST",
        body: JSON.stringify(resForm),
      });
      setSelectedTopic({ ...selectedTopic, resources: [...selectedTopic.resources, added] });
      setResForm({ title: "", resource_format: "External Link", url: "" });
      setNotice("Learning resource added.");
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleDeleteResource(resId) {
    try {
      await apiRequest(`/api/admin/resources/${resId}`, { method: "DELETE" });
      setSelectedTopic({
        ...selectedTopic,
        resources: selectedTopic.resources.filter((r) => r.id !== resId),
      });
      setNotice("Resource removed.");
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleSaveQuizSettings(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest(`/api/admin/quizzes/${selectedTopic.quiz.id}`, {
        method: "PUT",
        body: JSON.stringify({
          time_limit_minutes: Number(quizForm.time_limit_minutes),
          passing_percentage: Number(quizForm.passing_percentage),
          max_attempts: Number(quizForm.max_attempts),
          cooldown_minutes: Number(quizForm.cooldown_minutes),
          require_admin_approval: quizForm.require_admin_approval,
          scoring_policy: quizForm.scoring_policy,
        }),
      });
      setNotice("Assessment timer & retake policy updated.");
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleCreateQuestion(e) {
    e.preventDefault();
    setError("");
    try {
      await apiRequest(`/api/admin/quizzes/${selectedTopic.quiz.id}/questions`, {
        method: "POST",
        body: JSON.stringify({
          difficulty_level: newQForm.difficulty_level,
          question_text: newQForm.question_text,
          explanation: newQForm.explanation,
          options: [
            { option_key: "A", option_text: newQForm.optA, is_correct: newQForm.correct === "A" },
            { option_key: "B", option_text: newQForm.optB, is_correct: newQForm.correct === "B" },
            { option_key: "C", option_text: newQForm.optC, is_correct: newQForm.correct === "C" },
            { option_key: "D", option_text: newQForm.optD, is_correct: newQForm.correct === "D" },
          ],
        }),
      });
      setNewQForm({
        difficulty_level: "Intermediate",
        question_text: "",
        explanation: "",
        optA: "",
        optB: "",
        optC: "",
        optD: "",
        correct: "A",
      });
      setNotice("Question added to bank.");
      await loadQuestions(selectedTopic.quiz.id);
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleBulkImport() {
    setError("");
    try {
      const parsed = JSON.parse(bulkJson);
      const list = Array.isArray(parsed) ? parsed : parsed.questions;
      const res = await apiRequest(`/api/admin/quizzes/${selectedTopic.quiz.id}/questions/import`, {
        method: "POST",
        body: JSON.stringify({ questions: list }),
      });
      setBulkJson("");
      setNotice(`Imported ${res.imported} questions.`);
      await loadQuestions(selectedTopic.quiz.id);
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleDeleteQuestion(qid) {
    try {
      await apiRequest(`/api/admin/questions/${qid}`, { method: "DELETE" });
      await loadQuestions(selectedTopic.quiz.id);
      await onRefresh();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap gap-2">
          {tracks.map((tr, idx) => (
            <button
              key={tr.id}
              onClick={() => setSelectedTrackIdx(idx)}
              className={`px-4 py-2 rounded-md text-xs font-semibold border transition-colors ${
                selectedTrackIdx === idx
                  ? "bg-sap-blue text-white border-sap-blue"
                  : "bg-white text-sap-navy border-sap-border hover:bg-sap-surface"
              }`}
            >
              {tr.title} ({tr.total_topics} topics) · {tr.primary_focus || "Functional & Technical"}
            </button>
          ))}
        </div>

        <label className="corp-btn-secondary cursor-pointer text-xs">
          <Upload className="w-3.5 h-3.5" />
          Import / Sync Curriculum CSV
          <input type="file" accept=".csv" className="hidden" onChange={handleCsvUpload} />
        </label>
      </div>

      {notice && (
        <div className="text-xs bg-green-50 text-sap-pass border border-green-200 rounded px-3 py-2 flex justify-between">
          <span>{notice}</span>
          <button onClick={() => setNotice("")}><X className="w-3.5 h-3.5" /></button>
        </div>
      )}
      {error && (
        <div className="text-xs bg-red-50 text-sap-fail border border-red-200 rounded px-3 py-2">{error}</div>
      )}

      {activeTrack && (
        <div className="space-y-4">
          {activeTrack.modules.map((mod) => (
            <div key={mod.id} className="corp-card overflow-hidden">
              <div className="px-4 py-3 bg-sap-surface border-b border-sap-border flex items-center justify-between">
                <h3 className="text-sm font-semibold text-sap-navy">{mod.title}</h3>
                <span className="text-xs text-sap-slate">{mod.topics.length} topics</span>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-xs text-left">
                  <thead className="border-b border-sap-border text-sap-slate text-[11px] uppercase">
                    <tr>
                      <th className="py-2.5 px-4 w-16">#</th>
                      <th className="py-2.5 px-4">Topic Title</th>
                      <th className="py-2.5 px-4">Track Role</th>
                      <th className="py-2.5 px-4">Content</th>
                      <th className="py-2.5 px-4">Est. Read</th>
                      <th className="py-2.5 px-4">Resources</th>
                      <th className="py-2.5 px-4">Question Bank</th>
                      <th className="py-2.5 px-4 text-right">Manage</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-sap-border/60">
                    {mod.topics.map((tp) => (
                      <tr key={tp.id} className="hover:bg-sap-surface/40">
                        <td className="py-2.5 px-4 font-mono font-semibold text-sap-slate">{tp.topic_code}</td>
                        <td className="py-2.5 px-4 font-medium text-sap-navy">{tp.title}</td>
                        <td className="py-2.5 px-4">
                          <span
                            className={`px-2 py-0.5 rounded text-[11px] font-medium border ${
                              tp.audience_category === "Technical / Development"
                                ? "bg-indigo-50 text-indigo-800 border-indigo-200"
                                : "bg-teal-50 text-teal-800 border-teal-200"
                            }`}
                          >
                            {tp.audience_category || activeTrack.audience_label}
                          </span>
                        </td>
                        <td className="py-2.5 px-4">
                          {tp.has_learning_content ? (
                            <span className="text-sap-pass bg-green-50 px-2 py-0.5 rounded">
                              Published ({tp.computed_word_count}w)
                            </span>
                          ) : (
                            <span className="text-sap-slate bg-sap-surface px-2 py-0.5 rounded">
                              Not Added
                            </span>
                          )}
                        </td>
                        <td className="py-2.5 px-4 tabular-nums">{tp.estimated_reading_minutes} min</td>
                        <td className="py-2.5 px-4 tabular-nums">{tp.resources.length}</td>
                        <td className="py-2.5 px-4 tabular-nums">
                          {tp.quiz ? `${tp.quiz.active_question_count} Qs (${tp.quiz.time_limit_minutes}m)` : "—"}
                        </td>
                        <td className="py-2.5 px-4 text-right">
                          <button
                            onClick={() => openTopicEditor(tp)}
                            className="corp-btn-secondary !px-2.5 !py-1 text-xs"
                          >
                            Edit Topic &amp; Quiz
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Topic & Question Bank Editor Modal */}
      {selectedTopic && (
        <div className="fixed inset-0 bg-black/40 z-50 flex items-center justify-center p-4">
          <div className="corp-card max-w-4xl w-full max-h-[88vh] overflow-y-auto p-6 space-y-4">
            <div className="flex items-start justify-between gap-3">
              <div>
                <span className="text-xs font-mono text-sap-blue font-semibold">
                  Topic {selectedTopic.topic_code}
                </span>
                <h3 className="text-base font-semibold text-sap-navy">{selectedTopic.title}</h3>
              </div>
              <button onClick={() => setSelectedTopic(null)}><X className="w-4 h-4" /></button>
            </div>

            <div className="flex flex-wrap gap-2 border-b border-sap-border pb-2">
              {[
                { key: "content", label: "Learning Content & Reading Time", icon: BookOpen },
                { key: "resources", label: `Resources (${selectedTopic.resources.length})`, icon: ExternalLink },
                { key: "quiz", label: "Quiz Timer & Retake Policy", icon: ClipboardList },
                { key: "questions", label: `Question Bank (${questions.length})`, icon: ClipboardList },
              ].map((tb) => (
                <button
                  key={tb.key}
                  onClick={() => setTopicTab(tb.key)}
                  className={`px-3 py-1.5 rounded text-xs font-semibold ${
                    topicTab === tb.key
                      ? "bg-sap-blueLight text-sap-blue"
                      : "text-sap-slate hover:text-sap-navy"
                  }`}
                >
                  {tb.label}
                </button>
              ))}
            </div>

            {topicTab === "content" && (
              <form onSubmit={handleSaveContent} className="space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="text-xs text-sap-slate">
                    When content is present, reading time is calculated automatically as word count / 200 WPM.
                  </div>
                  <label className="corp-btn-secondary !py-1.5 text-xs cursor-pointer">
                    <Upload className="w-3.5 h-3.5" /> Upload .md / .txt Content
                    <input type="file" accept=".md,.txt" className="hidden" onChange={handleUploadContentFile} />
                  </label>
                </div>
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">
                    Manual Estimated Reading Time (minutes — used when content is empty)
                  </label>
                  <input
                    type="number"
                    min={1}
                    max={600}
                    className="corp-input max-w-xs"
                    value={contentForm.manual_estimated_minutes}
                    onChange={(e) =>
                      setContentForm({ ...contentForm, manual_estimated_minutes: e.target.value })
                    }
                  />
                </div>
                <div>
                  <label className="block text-xs font-medium text-sap-slate mb-1">
                    Learning Material (leave blank to display &ldquo;Learning content will be available soon.&rdquo;)
                  </label>
                  <textarea
                    rows={10}
                    className="corp-input font-mono text-xs"
                    placeholder="Enter structured training notes for this topic..."
                    value={contentForm.learning_content}
                    onChange={(e) =>
                      setContentForm({ ...contentForm, learning_content: e.target.value })
                    }
                  />
                </div>
                <div className="flex justify-end">
                  <button type="submit" className="corp-btn-primary">
                    <Save className="w-4 h-4" /> Save Content
                  </button>
                </div>
              </form>
            )}

            {topicTab === "resources" && (
              <div className="space-y-4">
                <div className="divide-y divide-sap-border border border-sap-border rounded">
                  {selectedTopic.resources.map((r) => (
                    <div key={r.id} className="p-3 flex items-center justify-between gap-3 text-xs">
                      <div className="min-w-0">
                        <div className="font-medium text-sap-navy">{r.title}</div>
                        <div className="text-sap-slate">
                          {r.resource_format} {r.url ? `· ${r.url}` : "· (no URL)"}
                        </div>
                      </div>
                      <button
                        onClick={() => handleDeleteResource(r.id)}
                        className="text-sap-fail hover:underline shrink-0"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  ))}
                </div>

                <form onSubmit={handleAddResource} className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-2">
                  <input
                    required
                    placeholder="Resource Title"
                    className="corp-input"
                    value={resForm.title}
                    onChange={(e) => setResForm({ ...resForm, title: e.target.value })}
                  />
                  <input
                    placeholder="Format (e.g. Course, PDF, Video)"
                    className="corp-input"
                    value={resForm.resource_format}
                    onChange={(e) => setResForm({ ...resForm, resource_format: e.target.value })}
                  />
                  <div className="flex gap-2">
                    <input
                      placeholder="https://... (optional)"
                      className="corp-input"
                      value={resForm.url}
                      onChange={(e) => setResForm({ ...resForm, url: e.target.value })}
                    />
                    <button type="submit" className="corp-btn-primary shrink-0">
                      <Plus className="w-4 h-4" />
                    </button>
                  </div>
                </form>
              </div>
            )}

            {topicTab === "quiz" && (
              <form onSubmit={handleSaveQuizSettings} className="space-y-4">
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                  <div>
                    <label className="block text-xs font-medium text-sap-slate mb-1">Time Limit (minutes)</label>
                    <input
                      type="number"
                      min={1}
                      max={180}
                      className="corp-input"
                      value={quizForm.time_limit_minutes}
                      onChange={(e) => setQuizForm({ ...quizForm, time_limit_minutes: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-sap-slate mb-1">Passing Percentage (%)</label>
                    <input
                      type="number"
                      min={1}
                      max={100}
                      className="corp-input"
                      value={quizForm.passing_percentage}
                      onChange={(e) => setQuizForm({ ...quizForm, passing_percentage: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-sap-slate mb-1">Max Attempts (0 = unlimited)</label>
                    <input
                      type="number"
                      min={0}
                      max={50}
                      className="corp-input"
                      value={quizForm.max_attempts}
                      onChange={(e) => setQuizForm({ ...quizForm, max_attempts: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-sap-slate mb-1">Wait Period Between Attempts (min)</label>
                    <input
                      type="number"
                      min={0}
                      className="corp-input"
                      value={quizForm.cooldown_minutes}
                      onChange={(e) => setQuizForm({ ...quizForm, cooldown_minutes: e.target.value })}
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-sap-slate mb-1">Final Status Scoring Policy</label>
                    <select
                      className="corp-input"
                      value={quizForm.scoring_policy}
                      onChange={(e) => setQuizForm({ ...quizForm, scoring_policy: e.target.value })}
                    >
                      <option value="highest">Highest Score</option>
                      <option value="latest">Latest Score</option>
                    </select>
                  </div>
                  <div className="flex items-center pt-5">
                    <label className="flex items-center gap-2 text-xs text-sap-navy">
                      <input
                        type="checkbox"
                        checked={quizForm.require_admin_approval}
                        onChange={(e) =>
                          setQuizForm({ ...quizForm, require_admin_approval: e.target.checked })
                        }
                      />
                      Require Admin Approval for Retakes
                    </label>
                  </div>
                </div>
                <div className="flex justify-end">
                  <button type="submit" className="corp-btn-primary">
                    <Save className="w-4 h-4" /> Save Policy
                  </button>
                </div>
              </form>
            )}

            {topicTab === "questions" && (
              <div className="space-y-5">
                {qLoading ? (
                  <div className="text-xs text-sap-slate">Loading questions...</div>
                ) : (
                  <div className="space-y-2 max-h-72 overflow-y-auto pr-1">
                    {questions.map((q, idx) => (
                      <div key={q.id} className="border border-sap-border rounded p-3 text-xs space-y-1.5">
                        <div className="flex justify-between gap-2">
                          <span className="font-semibold text-sap-navy">
                            Q{idx + 1} ({q.difficulty_level})
                          </span>
                          <button
                            onClick={() => handleDeleteQuestion(q.id)}
                            className="text-sap-fail hover:underline"
                          >
                            Delete
                          </button>
                        </div>
                        <p className="text-sap-navy">{q.question_text}</p>
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-1 text-[11px] text-sap-slate">
                          {q.options.map((o) => (
                            <div
                              key={o.id}
                              className={o.is_correct ? "text-sap-pass font-semibold" : ""}
                            >
                              {o.option_key}. {o.option_text}
                            </div>
                          ))}
                        </div>
                      </div>
                    ))}
                  </div>
                )}

                <form onSubmit={handleCreateQuestion} className="border-t border-sap-border pt-4 space-y-3">
                  <h4 className="text-xs font-semibold uppercase text-sap-slate">Add New Scenario Question</h4>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <select
                      className="corp-input"
                      value={newQForm.difficulty_level}
                      onChange={(e) => setNewQForm({ ...newQForm, difficulty_level: e.target.value })}
                    >
                      <option value="Foundation">Foundation</option>
                      <option value="Intermediate">Intermediate</option>
                      <option value="Advanced">Advanced</option>
                    </select>
                    <select
                      className="corp-input"
                      value={newQForm.correct}
                      onChange={(e) => setNewQForm({ ...newQForm, correct: e.target.value })}
                    >
                      <option value="A">Correct Answer: A</option>
                      <option value="B">Correct Answer: B</option>
                      <option value="C">Correct Answer: C</option>
                      <option value="D">Correct Answer: D</option>
                    </select>
                  </div>
                  <textarea
                    required
                    minLength={20}
                    rows={3}
                    placeholder="Scenario-based question text..."
                    className="corp-input"
                    value={newQForm.question_text}
                    onChange={(e) => setNewQForm({ ...newQForm, question_text: e.target.value })}
                  />
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    <input required placeholder="Option A" className="corp-input" value={newQForm.optA} onChange={(e) => setNewQForm({ ...newQForm, optA: e.target.value })} />
                    <input required placeholder="Option B" className="corp-input" value={newQForm.optB} onChange={(e) => setNewQForm({ ...newQForm, optB: e.target.value })} />
                    <input required placeholder="Option C" className="corp-input" value={newQForm.optC} onChange={(e) => setNewQForm({ ...newQForm, optC: e.target.value })} />
                    <input required placeholder="Option D" className="corp-input" value={newQForm.optD} onChange={(e) => setNewQForm({ ...newQForm, optD: e.target.value })} />
                  </div>
                  <textarea
                    required
                    rows={2}
                    placeholder="Technical explanation for the correct answer..."
                    className="corp-input"
                    value={newQForm.explanation}
                    onChange={(e) => setNewQForm({ ...newQForm, explanation: e.target.value })}
                  />
                  <button type="submit" className="corp-btn-primary text-xs">
                    <Plus className="w-3.5 h-3.5" /> Add Question
                  </button>
                </form>

                <div className="border-t border-sap-border pt-4 space-y-2">
                  <h4 className="text-xs font-semibold uppercase text-sap-slate">Bulk Import Questions (JSON)</h4>
                  <textarea
                    rows={3}
                    placeholder='[{"question_text":"...","explanation":"...","difficulty_level":"Intermediate","options":[{"option_key":"A","option_text":"...","is_correct":true},...]}]'
                    className="corp-input font-mono text-xs"
                    value={bulkJson}
                    onChange={(e) => setBulkJson(e.target.value)}
                  />
                  <button
                    type="button"
                    disabled={!bulkJson.trim()}
                    onClick={handleBulkImport}
                    className="corp-btn-secondary text-xs"
                  >
                    Import JSON Questions
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
