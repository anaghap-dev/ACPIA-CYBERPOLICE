import { AlertTriangle, Clock, Database, GitBranch, ShieldCheck, TrendingUp } from "lucide-react";

const icons = { Database, AlertTriangle, Clock, GitBranch };

export function Dashboard({ metrics }) {
  const cards = [
    ["Evidence Analyzed", metrics?.total_evidence ?? 0, "Database", "text-cyan-300 bg-cyan-400/10"],
    ["High Risk Leads", metrics?.high_risk_leads ?? 0, "AlertTriangle", "text-red-300 bg-red-400/10"],
    ["Connected Entities", metrics?.connected_entities ?? 0, "GitBranch", "text-violet-300 bg-violet-400/10"],
    ["Timeline Events", metrics?.timeline_events ?? 0, "Clock", "text-amber-300 bg-amber-400/10"],
  ];
  return (
    <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      {cards.map(([label, value, icon, color]) => {
        const Icon = icons[icon];
        return (
          <div key={label} className="cyber-panel-hover relative overflow-hidden p-5">
            <div className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-signal/60 to-transparent" />
            <div className="flex items-center justify-between gap-3">
              <span className="cyber-label">{label}</span>
              <div className={`flex h-9 w-9 items-center justify-center rounded-md ${color}`}><Icon className="h-4 w-4" /></div>
            </div>
            <div className="mt-4 flex items-end justify-between">
              <div className="text-4xl font-bold text-white">{value}</div>
              <div className="flex items-center gap-1 text-[10px] font-semibold text-emerald-400"><TrendingUp className="h-3 w-3" /> LIVE</div>
            </div>
          </div>
        );
      })}
      <div className="cyber-panel p-5 sm:col-span-2 xl:col-span-4">
        <div className="flex items-center gap-2 text-sm font-semibold text-white"><ShieldCheck className="h-4 w-4 text-signal" /> Threat distribution</div>
        <div className="mt-4 grid gap-3 sm:grid-cols-4">
          {Object.entries(metrics?.risk_breakdown || { Low: 0, Medium: 0, High: 0, Critical: 0 }).map(([level, count]) => (
            <div key={level} className="flex items-center justify-between rounded-md border border-line bg-[#0a121a] px-3 py-3">
              <span className="text-xs font-semibold uppercase text-slate-400">{level}</span>
              <span className="text-lg font-bold text-white">{count}</span>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
