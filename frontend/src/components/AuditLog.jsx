import { FileClock, Fingerprint } from "lucide-react";

export function AuditLog({ entries }) {
  return (
    <div className="cyber-panel overflow-hidden">
      <div className="flex items-center justify-between border-b border-line p-5">
        <div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-md bg-cyan-400/10 text-cyan-300"><FileClock className="h-5 w-5" /></div><div><h2 className="text-base font-semibold text-white">Chain of Custody Ledger</h2><p className="text-xs text-slate-500">Immutable-style event history for synthetic evidence operations</p></div></div>
        <span className="inline-flex items-center gap-2 text-[10px] font-bold uppercase text-emerald-300"><Fingerprint className="h-4 w-4" /> Integrity monitored</span>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full min-w-[820px] text-left">
          <thead className="border-b border-line bg-[#0a121a] text-[10px] font-bold uppercase text-slate-500"><tr><th className="px-5 py-3">Timestamp</th><th className="px-5 py-3">Custody Event</th><th className="px-5 py-3">Actor</th><th className="px-5 py-3">Case / Evidence</th><th className="px-5 py-3">Record Note</th></tr></thead>
          <tbody className="divide-y divide-line">
            {entries.map((entry, index) => (
              <tr key={entry.id} className="group hover:bg-signal/[0.03]">
                <td className="whitespace-nowrap px-5 py-4 font-mono text-xs text-slate-500">{new Date(entry.timestamp).toLocaleString()}</td>
                <td className="px-5 py-4"><div className="flex items-center gap-2"><span className="h-2 w-2 rounded-full bg-signal shadow-[0_0_8px_rgba(32,217,210,.7)]" /><span className="text-sm font-semibold text-white">{entry.action}</span></div></td>
                <td className="px-5 py-4 text-xs text-slate-400">{entry.actor}</td>
                <td className="px-5 py-4 font-mono text-[11px] text-cyan-300">{entry.evidence_id || entry.case_id}</td>
                <td className="max-w-sm px-5 py-4 text-xs leading-5 text-slate-500">{entry.note || `Custody event ${index + 1} recorded.`}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
