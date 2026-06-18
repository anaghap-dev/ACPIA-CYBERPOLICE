import { CheckCircle2, Fingerprint, UploadCloud } from "lucide-react";

export function EvidenceUpload({ onUpload, busy, receipt }) {
  return (
    <div className="cyber-panel p-5">
      <div className="flex items-center justify-between gap-3">
        <div>
          <h2 className="text-base font-semibold text-white">Secure evidence intake</h2>
          <p className="text-sm text-slate-500">JSON and CSV synthetic evidence only</p>
        </div>
        <UploadCloud className="h-5 w-5 text-signal" />
      </div>
      <label className="mt-4 flex cursor-pointer flex-col items-center justify-center rounded-lg border border-dashed border-signal/30 bg-signal/[0.03] px-4 py-10 text-center hover:border-signal/60 hover:bg-signal/[0.06]">
        <UploadCloud className="h-8 w-8 text-signal" />
        <span className="mt-2 text-sm font-medium text-white">Choose evidence file</span>
        <span className="text-xs text-slate-500">.json or .csv</span>
        <input className="sr-only" type="file" accept=".json,.csv" disabled={busy} onChange={(event) => event.target.files?.[0] && onUpload(event.target.files[0])} />
      </label>
      {receipt?.integrity && (
        <div className="mt-4 rounded-lg border border-emerald-300 bg-emerald-50 p-4">
          <div className="flex items-center gap-2 text-sm font-bold"><CheckCircle2 className="h-4 w-4" /> Evidence Integrity Verified</div>
          <div className="mt-3 flex items-start gap-2"><Fingerprint className="mt-0.5 h-4 w-4 shrink-0" /><div className="min-w-0"><div className="text-xs font-semibold">{receipt.integrity.algorithm}</div><div className="mt-1 break-all font-mono text-[11px] leading-5">{receipt.integrity.hash}</div></div></div>
          <div className="mt-3 text-xs">{receipt.inserted} records secured from {receipt.filename}</div>
        </div>
      )}
    </div>
  );
}
