import { Clock3, Radio } from "lucide-react";

const riskTone = {
  Low: "border-emerald-400/20 bg-emerald-400/10 text-emerald-300",
  Medium: "border-amber-400/20 bg-amber-400/10 text-amber-300",
  High: "border-orange-400/20 bg-orange-400/10 text-orange-300",
  Critical: "border-red-400/20 bg-red-400/10 text-red-300",
};

export function Timeline({ events }) {
  return (
    <div className="cyber-panel p-5 lg:p-6">
      <div className="flex items-center justify-between border-b border-line pb-4">
        <div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-md bg-amber-400/10 text-amber-300"><Clock3 className="h-5 w-5" /></div><div><h2 className="text-base font-semibold text-white">Reconstructed Event Timeline</h2><p className="text-xs text-slate-500">Chronological sequence generated from correlated evidence</p></div></div>
        <span className="text-xs font-semibold text-slate-500">{events.length} EVENTS</span>
      </div>
      <div className="mx-auto mt-6 max-w-5xl">
        {events.map((event, index) => (
          <div key={`${event.timestamp}-${index}`} className="relative grid grid-cols-[28px_1fr] gap-4 pb-5">
            {index < events.length - 1 && <span className="absolute left-[13px] top-7 h-full w-px bg-gradient-to-b from-signal/50 to-line" />}
            <div className="z-10 flex h-7 w-7 items-center justify-center rounded-full border border-signal/40 bg-[#0b161e] text-signal shadow-glow"><Radio className="h-3 w-3" /></div>
            <article className="cyber-panel-hover p-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div><div className="cyber-label">{new Date(event.timestamp).toLocaleString()}</div><h3 className="mt-1 text-sm font-semibold text-white">{event.source}</h3></div>
                <span className={`rounded-md border px-2 py-1 text-[10px] font-bold uppercase ${riskTone[event.risk_level] || riskTone.Low}`}>{event.risk_level || "Low"}</span>
              </div>
              <p className="mt-3 text-sm leading-6 text-slate-400">{event.summary}</p>
            </article>
          </div>
        ))}
        {!events.length && <div className="py-16 text-center text-sm text-slate-600">No reconstructed events available.</div>}
      </div>
    </div>
  );
}
