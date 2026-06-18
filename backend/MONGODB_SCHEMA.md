# MongoDB Schema

ACPIA uses MongoDB collections designed for flexible evidence ingestion and agent outputs.

## evidence

```json
{
  "_id": "ObjectId",
  "source": "demo-chat-export-A",
  "content_type": "message | metadata | media | transaction_note | post",
  "timestamp": "ISODate",
  "actor": "alias_northstar",
  "content": "Synthetic evidence text",
  "metadata": {
    "device": "DEV-A91X",
    "ip": "10.12.5.44",
    "account": "alias_northstar",
    "location": "Metro Mall",
    "hour": 21,
    "media_type": "image",
    "source_reliability": "low | medium | high"
  },
  "entities": {
    "names": ["Alex Stone"],
    "emails": ["relay.safe-demo@example.org"],
    "phones": ["555-013-4488"],
    "ips": ["10.12.5.44"],
    "devices": ["DEV-A91X"],
    "locations": ["Metro Mall"]
  },
  "categories": ["coordination", "evasion"],
  "risk_score": 78,
  "risk_level": "Low | Medium | High | Critical",
  "risk_reasons": ["Keyword signal: encrypted", "Unusual late-night timing"],
  "review_status": "Pending | Reviewed | Escalated | False Positive",
  "reviewed_by": "demo_investigator",
  "review_note": "Escalated from ACPIA demo console.",
  "reviewed_at": "ISODate",
  "uploaded_at": "ISODate"
}
```

Indexes: `timestamp`, `source`, `risk_level`, `review_status`.

## analysis

```json
{
  "_id": "ObjectId",
  "created_at": "ISODate",
  "summary": "Fused investigation summary",
  "findings": [{ "agent": "Threat Detection Agent", "title": "High suspicious pattern", "severity": "High", "detail": "..." }],
  "entities": { "devices": ["DEV-A91X"], "ips": ["10.12.5.44"] },
  "graph": { "nodes": [], "edges": [] },
  "timeline": [{ "timestamp": "ISODate", "source": "demo-chat-export-A", "risk_level": "High", "summary": "..." }],
  "risk_assessment": [{ "evidence_id": "...", "risk_level": "High", "risk_score": 78, "reason": "..." }],
  "recommendations": ["Prioritize Critical and High leads for human review."]
}
```

## audit_log

```json
{
  "_id": "ObjectId",
  "timestamp": "ISODate",
  "case_id": "ACPIA-DEMO-2026-001",
  "actor": "seed_script | demo_uploader | demo_investigator",
  "action": "Synthetic Evidence Seeded | Evidence Uploaded | Human Review: Escalated",
  "evidence_id": "ObjectId as string",
  "note": "Human-readable custody note",
  "metadata": {
    "source": "demo-chat-export-A",
    "content_type": "message",
    "review_status": "Escalated"
  }
}
```

Indexes: `timestamp`, `case_id`.
# Advanced agent collections

## `analysis`

In addition to the fused findings, each workflow document contains:

- `case_id`, `run_id`, `created_at`
- `workflow_engine`: `LangGraph` or `sequential-fallback`
- `workflow_status`: `pending_approval`, `completed`, `rejected`, or `changes_requested`
- `approval`: human-in-the-loop status, reviewer, note, and timestamp
- `reasoning_traces`: bounded Thought, Action, Observation records for each agent
- `retrieved_context`: ChromaDB RAG matches with evidence IDs and distances
- `memory_summary`: recalled memory episode counts per agent
- `graph.neo4j_sync`: Neo4j adapter status and synchronized counts

Indexes:

```javascript
db.analysis.createIndex({ run_id: 1 }, { unique: true, sparse: true })
db.analysis.createIndex({ workflow_status: 1 })
```

## `agent_memory`

```javascript
{
  case_id: "ACPIA-DEMO-2026-001",
  run_id: "uuid",
  agent: "Threat Detection Agent",
  summary: "Structured observation",
  status: "completed",
  created_at: ISODate()
}
```

Index:

```javascript
db.agent_memory.createIndex({ case_id: 1, agent: 1, created_at: -1 })
```

Only compact execution episodes are stored. Raw hidden model chain-of-thought is never persisted.
