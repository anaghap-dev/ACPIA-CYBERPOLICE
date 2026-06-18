const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, options);
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || `Request failed: ${response.status}`);
  }
  return response.json();
}

export const api = {
  dashboard: () => request("/api/dashboard"),
  connectionAlerts: () => request("/api/connection-alerts"),
  caseBriefing: () => request("/api/case-briefing"),
  evidence: () => request("/api/evidence"),
  uploadEvidence: (file) => {
    const form = new FormData();
    form.append("file", file);
    return request("/api/evidence/upload", { method: "POST", body: form });
  },
  runOrchestrator: () => request("/api/orchestrator/run", { method: "POST" }),
  approveRun: (runId, action, note = "") => request(`/api/orchestrator/runs/${runId}/approval`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ action, note }),
  }),
  latestAnalysis: () => request("/api/analysis/latest"),
  caseDetails: () => request("/api/case"),
  reviewQueue: () => request("/api/review-queue"),
  updateReview: (id, payload) => request(`/api/review-queue/${id}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  }),
  auditLog: () => request("/api/audit-log"),
  search: (params) => request(`/api/search?${new URLSearchParams(params)}`),
  graph: () => request("/api/graph"),
  timeline: () => request("/api/timeline"),
};
