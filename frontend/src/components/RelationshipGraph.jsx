import { useMemo, useState } from "react";
import ReactFlow, { Background, Controls, Handle, MiniMap, Position } from "reactflow";
import { Database, Fingerprint, MapPin, MonitorSmartphone, Network, Search, X } from "lucide-react";
import "reactflow/dist/style.css";

const kindIcons = { evidence: Database, device: MonitorSmartphone, location: MapPin };

function EntityNode({ data }) {
  const Icon = kindIcons[data?.kind] || Fingerprint;
  return (
    <div className="min-w-[170px] rounded-lg border border-signal/20 bg-[#101b25] p-3 shadow-xl">
      <Handle type="target" position={Position.Top} className="!bg-signal" />
      <div className="flex items-center gap-2">
        <div className="flex h-8 w-8 items-center justify-center rounded-md bg-signal/10 text-signal"><Icon className="h-4 w-4" /></div>
        <div className="min-w-0">
          <div className="truncate text-xs font-semibold text-white">{data?.label}</div>
          <div className="mt-0.5 text-[9px] font-bold uppercase text-slate-500">{data?.kind || "entity"}</div>
        </div>
      </div>
      <Handle type="source" position={Position.Bottom} className="!bg-signal" />
    </div>
  );
}

const nodeTypes = { entityNode: EntityNode };

function layout(nodes) {
  return nodes.map((node, index) => ({
    ...node,
    type: "entityNode",
    position: node.position || { x: (index % 4) * 235, y: Math.floor(index / 4) * 125 },
  }));
}

export function RelationshipGraph({ graph }) {
  const [query, setQuery] = useState("");
  const visibleGraph = useMemo(() => {
    const term = query.trim().toLowerCase();
    if (!term) return graph;
    const matchedIds = new Set(
      (graph.nodes || [])
        .filter((node) => `${node.data?.label || ""} ${node.data?.kind || ""}`.toLowerCase().includes(term))
        .map((node) => node.id)
    );
    const connectedIds = new Set(matchedIds);
    (graph.edges || []).forEach((edge) => {
      if (matchedIds.has(edge.source) || matchedIds.has(edge.target)) {
        connectedIds.add(edge.source);
        connectedIds.add(edge.target);
      }
    });
    return {
      nodes: (graph.nodes || []).filter((node) => connectedIds.has(node.id)),
      edges: (graph.edges || []).filter((edge) => connectedIds.has(edge.source) && connectedIds.has(edge.target)),
    };
  }, [graph, query]);

  return (
    <div className="cyber-panel overflow-hidden">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-line p-5">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-md bg-violet-400/10 text-violet-300"><Network className="h-5 w-5" /></div>
          <div><h2 className="text-base font-semibold text-white">Entity Relationship Network</h2><p className="text-xs text-slate-500">Accounts, devices, locations, addresses, and evidence links</p></div>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <label className="flex h-9 items-center gap-2 rounded-md border border-slate-300 bg-white px-3">
            <Search className="h-4 w-4" />
            <input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Find DEV101, IP, account..."
              className="w-52 bg-transparent text-sm outline-none"
            />
            {query && <button title="Clear graph search" onClick={() => setQuery("")}><X className="h-4 w-4" /></button>}
          </label>
          <span className="rounded border border-line px-2 py-1 text-[10px] font-semibold uppercase text-slate-500">{visibleGraph.nodes?.length || 0} nodes</span>
          <span className="rounded border border-line px-2 py-1 text-[10px] font-semibold uppercase text-slate-500">{visibleGraph.edges?.length || 0} links</span>
        </div>
      </div>
      <div className="h-[650px] bg-[#071017]">
        <ReactFlow key={query} nodeTypes={nodeTypes} nodes={layout(visibleGraph.nodes || [])} edges={visibleGraph.edges || []} fitView>
          <MiniMap pannable zoomable nodeColor="#20d9d2" maskColor="rgba(7,16,23,.72)" />
          <Controls />
          <Background gap={24} size={1} color="#1c3340" />
        </ReactFlow>
      </div>
    </div>
  );
}
