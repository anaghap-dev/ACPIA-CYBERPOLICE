import { Check, Flag, Scale, X } from "lucide-react";

const actions = [
  ["Reviewed", "Approve", Check, "bg-emerald-500 text-emerald-950 hover:bg-emerald-400"],
  ["False Positive", "Reject", X, "bg-red-500 text-white hover:bg-red-400"],
  ["Escalated", "Escalate", Flag, "bg-amber-400 text-amber-950 hover:bg-amber-300"],
];

export function ReviewQueue({ items, onAction }) {
  return (
    <div className="cyber-panel p-5">
      <div className="flex items-center justify-between border-b border-line pb-4"><div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-md bg-violet-400/10 text-violet-300"><Scale className="h-5 w-5" /></div><div><h2 className="text-base font-semibold text-white">Human Review Queue</h2><p className="text-xs text-slate-500">Investigator authorization for agent-prioritized leads</p></div></div><span className="rounded-md border border-line bg-[#0a121a] px-3 py-2 text-xs font-bold text-white">{items.length} PENDING</span></div>
      <div className="mt-4 grid gap-3">
        {items.map((item) => (
          <article key={item.id} className="cyber-panel-hover p-4">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div className="min-w-0 flex-1">
                <div className="flex flex-wrap items-center gap-2"><span className="text-sm font-semibold text-white">{item.source}</span><span className="rounded border border-red-400/20 bg-red-400/10 px-2 py-1 text-[10px] font-bold uppercase text-red-300">{item.risk_level} · {item.risk_score}</span><span className="rounded border border-line px-2 py-1 text-[10px] uppercase text-slate-500">{item.review_status || "Pending"}</span></div>
                <p className="mt-3 text-sm leading-6 text-slate-400">{item.content}</p>
                <div className="mt-3 flex flex-wrap gap-2">{(item.risk_reasons || []).map((reason) => <span key={reason} className="rounded bg-[#0a121a] px-2 py-1 text-[10px] text-slate-500 ring-1 ring-line">{reason}</span>)}</div>
              </div>
              <div className="flex flex-wrap gap-2">{actions.map(([value, label, Icon, classes]) => <button key={value} onClick={() => onAction(item.id, value)} className={`inline-flex h-9 items-center gap-2 rounded-md px-3 text-xs font-bold ${classes}`}><Icon className="h-3.5 w-3.5" /> {label}</button>)}</div>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
