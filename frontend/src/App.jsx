import { useEffect, useState } from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import { AlertCircle, BrainCircuit, LockKeyhole, Play, Radio } from "lucide-react";
import { api } from "./lib/api";
import { AuditLog } from "./components/AuditLog";
import { CaseDetails } from "./components/CaseDetails";
import { Dashboard } from "./components/Dashboard";
import { EvidenceUpload } from "./components/EvidenceUpload";
import { MediaModules } from "./components/MediaModules";
import { InvestigationInsights } from "./components/InvestigationInsights";
import { OrchestratorPanel } from "./components/OrchestratorPanel";
import { RelationshipGraph } from "./components/RelationshipGraph";
import { Reports } from "./components/Reports";
import { ReviewQueue } from "./components/ReviewQueue";
import { RiskAssessment } from "./components/RiskAssessment";
import { SearchPanel } from "./components/SearchPanel";
import { Timeline } from "./components/Timeline";
import { TopNav } from "./components/TopNav";

function Page({ title, description, children }) {
  return (
    <section className="grid gap-5">
      <div className="border-b border-line pb-4">
        <div className="cyber-label">Investigation Workspace</div>
        <h2 className="mt-1 text-2xl font-semibold text-white">{title}</h2>
        <p className="mt-1 text-sm text-slate-500">{description}</p>
      </div>
      {children}
    </section>
  );
}

export default function App() {
  const [metrics, setMetrics] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [graph, setGraph] = useState({ nodes: [], edges: [] });
  const [timeline, setTimeline] = useState([]);
  const [evidence, setEvidence] = useState([]);
  const [results, setResults] = useState([]);
  const [caseDetails, setCaseDetails] = useState(null);
  const [reviewQueue, setReviewQueue] = useState([]);
  const [auditLog, setAuditLog] = useState([]);
  const [connectionAlerts, setConnectionAlerts] = useState([]);
  const [briefing, setBriefing] = useState(null);
  const [uploadReceipt, setUploadReceipt] = useState(null);
  const [filters, setFilters] = useState({ q: "", entity: "", source: "", date: "", risk: "" });
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function refresh() {
    const [dashboard, latest, graphData, timelineData, evidenceData, caseData, queue, audit, alerts, caseBrief] = await Promise.all([
      api.dashboard(),
      api.latestAnalysis(),
      api.graph(),
      api.timeline(),
      api.evidence(),
      api.caseDetails(),
      api.reviewQueue(),
      api.auditLog(),
      api.connectionAlerts(),
      api.caseBriefing(),
    ]);
    setMetrics(dashboard);
    setAnalysis(latest);
    setGraph(graphData);
    setTimeline(timelineData);
    setEvidence(evidenceData);
    setResults(evidenceData);
    setCaseDetails(caseData);
    setReviewQueue(queue);
    setAuditLog(audit);
    setConnectionAlerts(alerts);
    setBriefing(caseBrief);
  }

  async function runOrchestrator() {
    setBusy(true);
    setMessage("Running coordinated agent workflow...");
    try {
      const result = await api.runOrchestrator();
      setAnalysis(result);
      await refresh();
      setMessage("Agent workflow completed.");
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  async function upload(file) {
    setBusy(true);
    try {
      const result = await api.uploadEvidence(file);
      setUploadReceipt(result);
      setMessage(`Uploaded ${result.inserted} records from ${result.filename}.`);
      await refresh();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  async function approveWorkflow(action) {
    if (!analysis?.run_id) return;
    setBusy(true);
    try {
      const updated = await api.approveRun(analysis.run_id, action, `${action} in ACPIA human approval console.`);
      setAnalysis(updated);
      setMessage(`Workflow ${action.toLowerCase()}.`);
      await refresh();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  async function search() {
    setResults(await api.search(filters));
  }

  async function reviewAction(id, action) {
    setBusy(true);
    try {
      await api.updateReview(id, { action, note: `${action} from ACPIA demo console.` });
      setMessage(`Marked evidence as ${action}.`);
      await refresh();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  useEffect(() => {
    refresh().catch((error) => setMessage(error.message));
  }, []);

  return (
    <main className="min-h-screen text-ink">
      <TopNav />
      <div className="mx-auto grid max-w-[1480px] gap-5 px-4 pb-10 pt-24 lg:px-7">
        {message && (
          <div className="flex items-center gap-2 rounded-lg border border-signal/20 bg-signal/5 px-4 py-3 text-sm text-cyan-100 shadow-glow">
            <AlertCircle className="h-4 w-4 text-signal" /> {message}
          </div>
        )}

        <Routes>
          <Route
            path="/"
            element={
              <Page title="Dashboard" description="Case overview, investigation metrics, and orchestrator control.">
                <section className="cyber-panel relative overflow-hidden p-6 lg:p-8">
                  <div className="scan-line pointer-events-none absolute inset-x-0 top-0 h-px bg-signal/50" />
                  <div className="absolute right-0 top-0 h-full w-1/2 bg-gradient-to-l from-signal/5 to-transparent" />
                  <div className="relative flex flex-col justify-between gap-6 lg:flex-row lg:items-center">
                    <div className="max-w-3xl">
                      <div className="mb-4 flex flex-wrap gap-2">
                        <span className="inline-flex items-center gap-2 rounded-md border border-emerald-500/20 bg-emerald-500/5 px-2.5 py-1 text-[10px] font-bold uppercase text-emerald-300"><Radio className="h-3 w-3" /> Live investigation</span>
                        <span className="inline-flex items-center gap-2 rounded-md border border-line bg-white/5 px-2.5 py-1 text-[10px] font-bold uppercase text-slate-400"><LockKeyhole className="h-3 w-3" /> Synthetic data only</span>
                      </div>
                      <h1 className="text-3xl font-bold text-white sm:text-4xl">Agentic Child Protection<br /><span className="text-signal">Investigation Assistant</span></h1>
                      <p className="mt-4 max-w-2xl text-sm leading-6 text-slate-400">AI-powered evidence fusion, threat correlation, and explainable lead prioritization for cyber-police investigation teams.</p>
                    </div>
                    <button onClick={runOrchestrator} disabled={busy} className="inline-flex h-12 shrink-0 items-center justify-center gap-3 rounded-md bg-signal px-6 text-sm font-bold text-[#041012] shadow-[0_0_35px_rgba(32,217,210,0.3)] hover:-translate-y-0.5 hover:bg-cyan-300 disabled:opacity-60">
                      {busy ? <BrainCircuit className="h-5 w-5 animate-pulse" /> : <Play className="h-5 w-5 fill-current" />} {busy ? "Agents Running..." : "Run Orchestrator"}
                    </button>
                  </div>
                </section>
                <CaseDetails details={caseDetails} />
                <Dashboard metrics={metrics} />
                <InvestigationInsights alerts={connectionAlerts} briefing={briefing} />
                <OrchestratorPanel onRun={runOrchestrator} onRefresh={refresh} onApproval={approveWorkflow} busy={busy} analysis={analysis} />
                <MediaModules evidence={evidence} analysis={analysis} />
              </Page>
            }
          />
          <Route
            path="/evidence-upload"
            element={
              <Page title="Evidence Upload" description="Upload synthetic JSON or CSV evidence for agent analysis.">
                <div className="grid gap-5 lg:grid-cols-[420px_1fr]">
                  <EvidenceUpload onUpload={upload} busy={busy} receipt={uploadReceipt} />
                  <SearchPanel filters={filters} setFilters={setFilters} results={evidence} onSearch={search} />
                </div>
              </Page>
            }
          />
          <Route
            path="/search"
            element={
              <Page title="Search" description="Search by keyword, entity, source, date, or risk level.">
                <SearchPanel filters={filters} setFilters={setFilters} results={results} onSearch={search} />
              </Page>
            }
          />
          <Route
            path="/timeline"
            element={
              <Page title="Timeline" description="Chronological reconstruction of synthetic evidence events.">
                <Timeline events={timeline} />
              </Page>
            }
          />
          <Route
            path="/relationship-graph"
            element={
              <Page title="Relationship Graph" description="Interactive links between evidence, entities, devices, IPs, accounts, and locations.">
                <RelationshipGraph graph={graph} />
              </Page>
            }
          />
          <Route
            path="/risk-assessment"
            element={
              <Page title="Risk Assessment" description="Prioritized leads with explainable AI reasons.">
                <RiskAssessment analysis={analysis} />
              </Page>
            }
          />
          <Route
            path="/review-queue"
            element={
              <Page title="Review Queue" description="Human triage workflow for medium, high, and critical leads.">
                <ReviewQueue items={reviewQueue} onAction={reviewAction} />
              </Page>
            }
          />
          <Route
            path="/audit-log"
            element={
              <Page title="Audit Log" description="Chain-of-custody events for evidence and human review actions.">
                <AuditLog entries={auditLog} />
              </Page>
            }
          />
          <Route
            path="/reports"
            element={
              <Page title="Reports" description="Generate PDF-ready investigation summaries.">
                <Reports analysis={analysis} />
              </Page>
            }
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </main>
  );
}
