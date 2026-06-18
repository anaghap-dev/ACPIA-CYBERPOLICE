import { Search } from "lucide-react";

export function SearchPanel({ filters, setFilters, results, onSearch }) {
  const update = (key, value) => setFilters((current) => ({ ...current, [key]: value }));
  return (
    <div className="cyber-panel p-5">
      <div className="flex items-center justify-between gap-3">
        <h2 className="text-base font-semibold text-white">Intelligent evidence search</h2>
        <button onClick={onSearch} className="inline-flex h-9 items-center gap-2 rounded-md bg-signal px-3 text-sm font-bold text-[#041012] hover:bg-cyan-300">
          <Search className="h-4 w-4" /> Search
        </button>
      </div>
      <div className="mt-4 grid gap-3 md:grid-cols-5">
        <input className="cyber-input" placeholder="Keyword" value={filters.q} onChange={(e) => update("q", e.target.value)} />
        <input className="cyber-input" placeholder="Entity" value={filters.entity} onChange={(e) => update("entity", e.target.value)} />
        <input className="cyber-input" placeholder="Source" value={filters.source} onChange={(e) => update("source", e.target.value)} />
        <input className="cyber-input" type="date" value={filters.date} onChange={(e) => update("date", e.target.value)} />
        <select className="cyber-input" value={filters.risk} onChange={(e) => update("risk", e.target.value)}>
          <option value="">Any risk</option>
          <option>Low</option><option>Medium</option><option>High</option><option>Critical</option>
        </select>
      </div>
      <div className="mt-4 max-h-96 divide-y divide-line overflow-auto">
        {results.map((item) => (
          <div key={item.id} className="py-3">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-sm font-semibold text-ink">{item.source}</span>
              <span className="rounded-md bg-slate-100 px-2 py-1 text-xs text-slate-700">{item.risk_level}</span>
              <span className="text-xs text-slate-500">{new Date(item.timestamp).toLocaleString()}</span>
            </div>
            <p className="mt-1 text-sm text-slate-400">{item.content}</p>
            <div className="mt-2 flex flex-wrap gap-2">
              {(item.risk_reasons || []).map((reason) => (
                <span key={reason} className="rounded-md bg-amber-50 px-2 py-1 text-xs text-amber-800">{reason}</span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
