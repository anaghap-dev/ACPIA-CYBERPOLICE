import { AlertTriangle, Crosshair } from "lucide-react";

const tones = {
  Low: "border-emerald-400/25 bg-emerald-400/10 text-emerald-300",
  Medium: "border-amber-400/25 bg-amber-400/10 text-amber-300",
  High: "border-orange-400/25 bg-orange-400/10 text-orange-300",
  Critical: "border-red-400/25 bg-red-400/10 text-red-300 shadow-[0_0_22px_rgba(248,113,113,.1)]",
};

export function RiskAssessment({ analysis }) {
  const leads = analysis?.risk_assessment || [];
  return (
    <div className="cyber-panel p-5">
      <div className="flex items-center justify-between gap-3 border-b border-line pb-4">
        <div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-md bg-red-400/10 text-red-300"><Crosshair className="h-5 w-5" /></div><div><h2 className="text-base font-semibold text-white">Prioritized Threat Leads</h2><p className="text-xs text-slate-500">Explainable scoring with investigator-readable evidence factors</p></div></div>
        <AlertTriangle className="h-5 w-5 text-amber" />
      </div>
      <div className="mt-4 grid gap-3">
        {!leads.length && <div className="rounded-md border border-dashed border-line p-10 text-center text-sm text-slate-600">Run the orchestrator to generate prioritized leads.</div>}
        {leads.map((lead, index) => (
          <article key={lead.evidence_id} className="cyber-panel-hover grid gap-4 p-4 lg:grid-cols-[52px_1fr_auto] lg:items-center">
            <div className="flex h-11 w-11 items-center justify-center rounded-md border border-line bg-[#0a121a] text-lg font-bold text-slate-500">{String(index + 1).padStart(2, "0")}</div>
            <div>
              <div className="flex flex-wrap items-center gap-2"><h3 className="text-sm font-semibold text-white">{lead.source}</h3><span className="text-xs text-slate-600">{lead.actor || "Unknown actor"}</span></div>
              <p className="mt-2 text-sm text-slate-400">{lead.reason}</p>
              <div className="mt-3 flex flex-wrap gap-2">{(lead.risk_reasons || []).map((reason) => <span key={reason} className="rounded border border-line bg-[#0a121a] px-2 py-1 text-[10px] text-slate-400">{reason}</span>)}</div>
            </div>
            <div className={`min-w-28 rounded-md border px-4 py-3 text-center ${tones[lead.risk_level] || tones.Low}`}><div className="text-[10px] font-bold uppercase">{lead.risk_level}</div><div className="mt-1 text-2xl font-bold">{lead.risk_score}</div></div>
          </article>
        ))}
      </div>
    </div>
  );
}
