import { AlertOctagon, Clock3, Fingerprint, Link2, Radio, Sparkles } from "lucide-react";
import { useState } from "react";

export function InvestigationInsights({ alerts, briefing }) {
  const [showBriefing, setShowBriefing] = useState(false);
  return (
    <div className="grid gap-5 xl:grid-cols-[1.25fr_1fr]">
      <section className="cyber-panel overflow-hidden">
        <div className="flex items-center justify-between border-b border-slate-300 p-5">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-md bg-red-100"><AlertOctagon className="h-5 w-5" /></div>
            <div><h2 className="text-base font-semibold">Evidence Connection Alerts</h2><p className="text-xs text-slate-500">Cross-source links requiring investigator attention</p></div>
          </div>
          <span className="rounded-md border border-slate-300 bg-slate-50 px-3 py-1 text-xs font-bold">{alerts.length} DETECTED</span>
        </div>
        <div className="grid max-h-[420px] gap-3 overflow-auto p-4">
          {alerts.map((alert) => (
            <article key={`${alert.type}-${alert.value}`} className="rounded-lg border border-slate-300 bg-white p-4 shadow-sm hover:border-cyan-600">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div className="flex gap-3">
                  <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-md bg-cyan-50"><Link2 className="h-4 w-4" /></div>
                  <div>
                    <div className="text-[11px] font-bold uppercase text-slate-500">Shared {alert.type}</div>
                    <h3 className="mt-1 text-base font-bold">{alert.value}</h3>
                  </div>
                </div>
                <span className="rounded-md bg-amber-100 px-2 py-1 text-xs font-bold">Priority {alert.priority}</span>
              </div>
              <p className="mt-3 text-sm text-slate-600">{alert.summary}</p>
              <div className="mt-3 flex flex-wrap gap-2">
                {alert.sources.map((source) => <span key={source} className="rounded border border-slate-300 bg-slate-50 px-2 py-1 text-xs">{source}</span>)}
                {alert.time_span_minutes != null && <span className="inline-flex items-center gap-1 rounded border border-slate-300 bg-slate-50 px-2 py-1 text-xs"><Clock3 className="h-3 w-3" /> {alert.time_span_minutes} min span</span>}
              </div>
            </article>
          ))}
          {!alerts.length && <div className="p-8 text-center text-sm text-slate-500">No cross-source connections detected yet.</div>}
        </div>
      </section>

      <section className="cyber-panel p-5">
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-md bg-violet-100"><Sparkles className="h-5 w-5" /></div><div><h2 className="text-base font-semibold">Live Case Briefing</h2><p className="text-xs text-slate-500">Command-level summary for rapid briefing</p></div></div>
          <button onClick={() => setShowBriefing((value) => !value)} className="inline-flex h-9 items-center gap-2 rounded-md bg-cyan-600 px-3 text-xs font-bold hover:bg-cyan-500"><Radio className="h-4 w-4" /> Brief Me</button>
        </div>
        <div className="mt-5 rounded-lg border border-slate-300 bg-slate-50 p-4">
          <div className="text-[11px] font-bold uppercase text-slate-500">Situation</div>
          <p className="mt-2 text-lg font-bold leading-7">{briefing?.headline || "Case briefing will appear after evidence analysis."}</p>
        </div>
        {showBriefing && briefing && (
          <div className="mt-4 grid gap-3">
            <p className="text-sm leading-6 text-slate-600">{briefing.summary}</p>
            <div className="rounded-md border border-slate-300 p-3">
              <div className="flex items-center gap-2 text-xs font-bold uppercase text-slate-500"><Fingerprint className="h-4 w-4" /> Strongest connection</div>
              <p className="mt-2 text-sm font-semibold">{briefing.top_connection ? `${briefing.top_connection.value} across ${briefing.top_connection.sources.join(", ")}` : "No connection available."}</p>
            </div>
            <div className="rounded-md border border-slate-300 p-3">
              <div className="text-xs font-bold uppercase text-slate-500">Recommended next actions</div>
              <ol className="mt-2 grid gap-2">
                {(briefing.recommended_actions || []).map((action, index) => <li key={action} className="flex gap-2 text-sm"><span className="font-bold text-cyan-800">{index + 1}.</span>{action}</li>)}
              </ol>
            </div>
            <div className="text-xs font-semibold text-slate-500">{briefing.peak_activity}</div>
          </div>
        )}
      </section>
    </div>
  );
}
