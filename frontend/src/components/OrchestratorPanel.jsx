import {
  BrainCircuit, Check, ChevronRight, Database, FileText, GitFork, Loader2,
  Network, Play, RefreshCcw, RotateCcw, Search, ShieldAlert, Timer, UserSearch, X,
} from "lucide-react";

const agents = [
  ["Content Agent", Search, "Content Analysis Agent"],
  ["Threat Agent", ShieldAlert, "Threat Detection Agent"],
  ["Entity Agent", UserSearch, "Entity Extraction Agent"],
  ["Timeline Agent", Timer, "Timeline Reconstruction Agent"],
  ["Risk Agent", BrainCircuit, "Risk Assessment Agent"],
  ["Report Agent", FileText, "Intelligence Fusion Agent"],
];

const mcpTools = [
  ["Evidence MCP", Database, "Evidence retrieval"],
  ["Timeline MCP", Timer, "Chronology tools"],
  ["Graph MCP", GitFork, "Entity relationships"],
  ["Risk MCP", ShieldAlert, "Lead prioritization"],
];

function TraceCard({ trace }) {
  const tones = ["text-violet-300 bg-violet-400/10", "text-cyan-300 bg-cyan-400/10", "text-emerald-300 bg-emerald-400/10"];
  return (
    <div className="cyber-panel-hover p-4">
      <div className="flex items-center justify-between gap-3">
        <div>
          <div className="text-sm font-semibold text-white">{trace.agent}</div>
          <div className="mt-0.5 text-xs text-slate-500">{trace.objective}</div>
        </div>
        <span className="rounded-md border border-emerald-500/20 bg-emerald-500/5 px-2 py-1 text-[10px] font-bold uppercase text-emerald-300">{trace.status}</span>
      </div>
      <div className="mt-4 grid gap-2 lg:grid-cols-3">
        {(trace.steps || []).map((step, index) => (
          <div key={index} className="rounded-md border border-line bg-[#0a121a] p-3">
            <div className={`mb-2 inline-flex rounded px-2 py-1 text-[10px] font-bold uppercase ${tones[index] || tones[2]}`}>{step.type}</div>
            <p className="text-xs leading-5 text-slate-400">{step.content || `${step.tool} using ${step.input}`}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export function OrchestratorPanel({ onRun, onRefresh, onApproval, busy, analysis }) {
  const pending = analysis?.workflow_status === "pending_approval";
  const traces = analysis?.reasoning_traces || [];
  return (
    <div className="grid gap-5">
      <section className="cyber-panel overflow-hidden">
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-line p-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-md border border-signal/30 bg-signal/10 text-signal"><Network className="h-5 w-5" /></div>
            <div>
              <h2 className="text-base font-semibold text-white">Agent Workflow</h2>
              <p className="text-xs text-slate-500">LangGraph coordinated investigation pipeline</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <span className="rounded-md border border-line bg-[#0a121a] px-3 py-2 text-xs text-slate-400">
              {analysis?.workflow_engine || "Runtime ready"} · {(analysis?.workflow_status || "standby").replace("_", " ")}
            </span>
            <button title="Refresh data" onClick={onRefresh} className="flex h-9 w-9 items-center justify-center rounded-md border border-line bg-white/5 text-slate-400 hover:border-signal/40 hover:text-signal">
              <RefreshCcw className="h-4 w-4" />
            </button>
            <button onClick={onRun} disabled={busy} className="inline-flex h-9 items-center gap-2 rounded-md bg-signal px-4 text-xs font-bold text-[#041012] shadow-[0_0_22px_rgba(32,217,210,0.25)] hover:bg-cyan-300 disabled:opacity-60">
              {busy ? <Loader2 className="h-4 w-4 animate-spin" /> : <Play className="h-4 w-4 fill-current" />} Run Orchestrator
            </button>
          </div>
        </div>
        <div className="grid gap-0 p-5 sm:grid-cols-2 xl:grid-cols-6">
          {agents.map(([label, Icon, agentName], index) => {
            const complete = traces.some((trace) => trace.agent === agentName);
            return (
              <div key={label} className="relative flex items-center">
                <div className={`w-full rounded-md border p-3 ${complete ? "border-signal/30 bg-signal/5" : "border-line bg-[#0a121a]"}`}>
                  <div className="flex items-center justify-between">
                    <Icon className={`h-4 w-4 ${complete ? "text-signal" : "text-slate-600"}`} />
                    <span className={`h-2 w-2 rounded-full ${complete ? "bg-emerald-400 shadow-[0_0_8px_#34d399]" : "bg-slate-700"}`} />
                  </div>
                  <div className="mt-3 text-xs font-semibold text-white">{label}</div>
                  <div className="mt-1 text-[10px] uppercase text-slate-600">{complete ? "Complete" : busy ? "Queued" : "Standby"}</div>
                </div>
                {index < agents.length - 1 && <ChevronRight className="mx-1 hidden h-4 w-4 shrink-0 text-slate-700 xl:block" />}
              </div>
            );
          })}
        </div>
        {pending && (
          <div className="flex flex-wrap items-center justify-between gap-3 border-t border-amber-500/20 bg-amber-500/5 px-5 py-3">
            <div className="text-xs font-semibold text-amber-200">Human authorization required for high-impact findings</div>
            <div className="flex gap-2">
              <button onClick={() => onApproval("Approved")} className="inline-flex h-8 items-center gap-1 rounded-md bg-emerald-500 px-3 text-xs font-bold text-emerald-950"><Check className="h-3.5 w-3.5" /> Approve</button>
              <button onClick={() => onApproval("Changes Requested")} className="inline-flex h-8 items-center gap-1 rounded-md border border-line bg-white/5 px-3 text-xs font-semibold text-white"><RotateCcw className="h-3.5 w-3.5" /> Revise</button>
              <button onClick={() => onApproval("Rejected")} className="inline-flex h-8 items-center gap-1 rounded-md bg-red-500 px-3 text-xs font-bold text-white"><X className="h-3.5 w-3.5" /> Reject</button>
            </div>
          </div>
        )}
      </section>

      <div className="grid gap-5 xl:grid-cols-[1.5fr_1fr]">
        <section>
          <div className="mb-3 flex items-center justify-between">
            <div>
              <h2 className="text-base font-semibold text-white">ReAct Reasoning Trace</h2>
              <p className="text-xs text-slate-500">Auditable Thought → Action → Observation execution trail</p>
            </div>
            <span className="rounded-md border border-line bg-panel px-2 py-1 text-xs text-slate-400">{traces.length} traces</span>
          </div>
          <div className="grid max-h-[620px] gap-3 overflow-auto pr-1">
            {traces.length ? traces.map((trace, index) => <TraceCard key={`${trace.agent}-${index}`} trace={trace} />) : (
              <div className="cyber-panel p-8 text-center text-sm text-slate-500">Run the orchestrator to reveal agent reasoning traces.</div>
            )}
          </div>
        </section>

        <div className="grid content-start gap-5">
          <section className="cyber-panel p-4">
            <div className="flex items-center gap-2"><Database className="h-4 w-4 text-violet-300" /><h2 className="text-sm font-semibold text-white">RAG Retrieval</h2></div>
            <p className="mt-1 text-xs text-slate-500">ChromaDB context selected for this run</p>
            <div className="mt-3 grid gap-2">
              {(analysis?.retrieved_context || []).slice(0, 4).map((item, index) => (
                <div key={item.evidence_id || index} className="rounded-md border border-line bg-[#0a121a] p-3 hover:border-violet-400/40">
                  <div className="flex justify-between gap-2 text-[10px] font-semibold uppercase text-violet-300"><span>{item.evidence_id}</span><span>{item.distance != null ? `${Number(item.distance).toFixed(2)} distance` : "match"}</span></div>
                  <p className="mt-2 line-clamp-3 text-xs leading-5 text-slate-400">{item.content}</p>
                </div>
              ))}
              {!analysis?.retrieved_context?.length && <div className="rounded-md border border-dashed border-line p-5 text-center text-xs text-slate-600">No context retrieved yet</div>}
            </div>
          </section>
          <section className="cyber-panel p-4">
            <div className="flex items-center gap-2"><Network className="h-4 w-4 text-signal" /><h2 className="text-sm font-semibold text-white">MCP Tools</h2></div>
            <div className="mt-3 grid grid-cols-2 gap-2">
              {mcpTools.map(([label, Icon, detail]) => (
                <div key={label} className="rounded-md border border-line bg-[#0a121a] p-3 hover:border-signal/40">
                  <div className="flex items-center justify-between"><Icon className="h-4 w-4 text-signal" /><span className="signal-dot" /></div>
                  <div className="mt-3 text-xs font-semibold text-white">{label}</div>
                  <div className="mt-1 text-[10px] text-slate-600">{detail}</div>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}
