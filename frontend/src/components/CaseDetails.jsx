import { BriefcaseBusiness } from "lucide-react";

export function CaseDetails({ details }) {
  return (
    <div className="cyber-panel p-5">
      <div className="flex items-center justify-between gap-3">
        <div>
          <h2 className="text-base font-semibold text-white">Active Case File</h2>
          <p className="font-mono text-xs text-signal">{details?.case_id || "ACPIA-DEMO"}</p>
        </div>
        <BriefcaseBusiness className="h-5 w-5 text-signal" />
      </div>
      <div className="mt-4 grid gap-3 md:grid-cols-4">
        {[
          ["Status", details?.status],
          ["Classification", details?.classification],
          ["Lead unit", details?.lead_unit],
          ["Opened", details?.opened_at ? new Date(details.opened_at).toLocaleString() : "-"],
        ].map(([label, value]) => (
          <div key={label} className="rounded-md border border-line bg-[#0a121a] p-3">
            <div className="text-xs font-medium text-slate-500">{label}</div>
            <div className="mt-1 text-sm font-semibold text-white">{value || "-"}</div>
          </div>
        ))}
      </div>
      <p className="mt-4 text-sm leading-6 text-slate-400">{details?.summary}</p>
      <div className="mt-4 grid gap-2 md:grid-cols-3">
        {(details?.scope || []).map((item) => (
          <div key={item} className="rounded-md border border-line bg-white/[0.02] px-3 py-2 text-xs leading-5 text-slate-400">{item}</div>
        ))}
      </div>
    </div>
  );
}
