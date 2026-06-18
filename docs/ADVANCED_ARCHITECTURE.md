# ACPIA Advanced Agentic Architecture

All records and examples in this project are synthetic. The architecture is intended for a controlled hackathon demonstration, not autonomous operational decision-making.

## System Architecture

```mermaid
flowchart LR
    UI["React Investigation Console"] --> API["FastAPI Control Plane"]
    API --> LG["LangGraph Orchestrator"]
    LG --> RAG["ChromaDB RAG"]
    LG --> REACT["ReAct Agent Runtime"]
    REACT --> MCP["MCP Tool Hub"]
    MCP --> EMCP["Evidence MCP"]
    MCP --> TMCP["Timeline MCP"]
    MCP --> GMCP["Graph MCP"]
    MCP --> RMCP["Risk MCP"]
    LG --> MEM["MongoDB Agent Memory"]
    LG --> KG["Neo4j Knowledge Graph"]
    LG --> HITL{"Human Approval Gate"}
    HITL -->|Approve| FINAL["Fused Intelligence"]
    HITL -->|Reject or revise| QUEUE["Review Queue"]
    API --> MONGO["MongoDB Evidence and Audit Store"]
```

## LangGraph Workflow

```mermaid
flowchart TD
    START --> RAG["Index and retrieve RAG context"]
    RAG --> ENTITY["Entity Extraction ReAct"]
    ENTITY --> CONTENT["Content Analysis ReAct"]
    CONTENT --> THREAT["Threat Detection ReAct"]
    THREAT --> CORRELATE["Source Correlation ReAct"]
    CORRELATE --> PATTERN["Activity Pattern ReAct"]
    PATTERN --> MEDIA["Synthetic Media ReAct"]
    MEDIA --> OCR["Image OCR ReAct"]
    OCR --> TRANSCRIPT["Transcript Analysis ReAct"]
    TRANSCRIPT --> MAP["Metadata Mapping ReAct"]
    MAP --> TIMELINE["Timeline Reconstruction ReAct"]
    TIMELINE --> RISK["Risk Assessment ReAct"]
    RISK --> FUSION["Intelligence Fusion ReAct"]
    FUSION --> NEO4J["Sync Neo4j graph"]
    NEO4J --> GATE{"High or Critical lead?"}
    GATE -->|Yes| APPROVAL["Pending investigator approval"]
    GATE -->|No| COMPLETE["Completed"]
    APPROVAL -->|Approved| COMPLETE
    APPROVAL -->|Rejected| REJECTED["Rejected"]
    APPROVAL -->|Changes requested| REVISE["Changes requested"]
```

## ReAct Trace Contract

Every agent execution emits a bounded, investigator-readable trace:

1. `thought`: the objective, available retrieved context, and evidentiary constraint.
2. `action`: the MCP-style tool URI selected by the agent runtime.
3. `observation`: a structured result count or a safely captured failure.

These traces explain workflow mechanics and evidence factors. They do not expose private model chain-of-thought. Risk decisions continue to include explicit `risk_reasons` tied to synthetic evidence.

## Shared State And Memory

`InvestigationState` carries records, findings, graph, timeline, risks, retrieved context, traces, errors, and approval status through LangGraph. MongoDB stores compact per-agent memory episodes keyed by `case_id`, `run_id`, and agent. Subsequent runs recall the five most recent episodes for each agent.

## RAG

ChromaDB stores local synthetic evidence chunks. ACPIA uses a deterministic hash embedding that requires no model download, making the demo reproducible and network-independent. Replace `HashEmbeddingFunction` with an approved embedding provider for a controlled deployment.

## MCP Servers

Each server uses the Python MCP SDK and stdio transport:

```bash
python -m app.mcp.evidence_server
python -m app.mcp.timeline_server
python -m app.mcp.graph_server
python -m app.mcp.risk_server
```

The LangGraph runtime uses the same contracts through the in-process `MCPToolHub`, avoiding four child processes during the normal demo. External MCP clients can run the standalone servers.

## Human Approval

Runs that meet the configured risk threshold receive `workflow_status=pending_approval`. An investigator can approve, reject, or request changes. Every action is recorded in the existing chain-of-custody audit log.

## Resilience

- Without LangGraph installed, the same typed nodes execute through the sequential fallback.
- Without ChromaDB, the workflow continues with empty retrieved context.
- Without Neo4j credentials, graph sync reports `disabled`; React Flow and MongoDB graph output still work.
- Without Gemini, the deterministic local fusion summary remains active.
