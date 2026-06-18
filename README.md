# ACPIA - Agentic Child Protection Investigation Assistant

ACPIA is a cyber-police hackathon MVP that demonstrates an agentic investigation assistant using only synthetic/demo data. It ingests JSON/CSV evidence, runs a coordinated set of analysis agents, visualizes relationships, reconstructs timelines, supports intelligent search, and exports PDF reports.

> Safety note: this project ships only with synthetic data. Do not upload real victim data, illegal material, or operational law-enforcement records into this demo system.

## Stack

- Frontend: React + Vite + Tailwind CSS
- Backend: FastAPI
- Database: MongoDB via Motor
- Graph visualization: React Flow
- AI integration: Gemini API, with deterministic local fallback when no key is configured
- Agent orchestration: LangGraph with a deterministic sequential fallback
- Retrieval: ChromaDB with offline deterministic embeddings
- Knowledge graph: Neo4j, with MongoDB/React Flow fallback
- Tool protocol: four standalone Model Context Protocol servers
- Reporting: jsPDF

## Features

- Dashboard metrics for evidence, high-risk leads, timeline events, and connected entities
- Case details page with demo case metadata, scope, status, and counts
- JSON and CSV evidence upload
- Agent orchestrator coordinating content analysis, threat detection, entity extraction, source correlation, metadata mapping, timeline reconstruction, activity pattern analysis, synthetic media placeholder checks, risk assessment, and intelligence fusion
- Explainable AI risk reasons stored on each evidence record and shown in search/review views
- Human review queue with Mark Reviewed, Escalate, and False Positive actions
- Audit log / chain-of-custody page for seed, upload, and human review events
- Placeholder image OCR, audio transcript, and video transcript analysis modules
- Intelligent search by keyword, entity, source, date, and risk level
- Interactive relationship graph using React Flow
- PDF investigation report generation in the browser
- ReAct execution contract for every investigation agent with bounded explainable traces
- Shared LangGraph state and persistent per-agent MongoDB memory
- ChromaDB evidence retrieval for context-efficient RAG
- Evidence, timeline, graph, and risk assessment MCP servers
- Human-in-the-loop approval gate for high-impact agent runs
- Optional Neo4j synchronization of investigation entities and relationships
- SHA-256 integrity receipt for every uploaded evidence file
- Cross-source connection alerts for shared devices, IPs, accounts, and locations
- Live investigator briefing with peak activity, strongest connection, top lead, and recommended actions

See [Advanced Architecture](docs/ADVANCED_ARCHITECTURE.md) for system and workflow diagrams.

## Quick Start

### 1. Start MongoDB and optional Neo4j

With Docker:

```bash
docker compose up -d mongo
```

Or use a local MongoDB instance and set `MONGODB_URI` in `backend/.env`.

For the full advanced architecture:

```bash
cd deployment
docker compose up -d mongo neo4j
```

### 2. Backend

```bash
cd backend
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python seed.py
uvicorn app.main:app --reload --port 8000
```

Optional Gemini integration:

```bash
# backend/.env
GEMINI_API_KEY=your_key_here
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=acpia-demo-password
```

When unset, ACPIA uses a safe deterministic mock analysis path suitable for demos.

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL, usually `http://localhost:5173`.

## API Overview

- `GET /health` - service health
- `GET /api/dashboard` - dashboard metrics
- `GET /api/case` - case details summary
- `GET /api/evidence` - list evidence records
- `POST /api/evidence/upload` - upload `.json` or `.csv` evidence
- `GET /api/connection-alerts` - list prioritized cross-source evidence connections
- `GET /api/case-briefing` - generate a concise live investigator briefing
- `POST /api/orchestrator/run` - run all investigation agents
- `GET /api/orchestrator/runs?status=pending_approval` - list workflow runs
- `GET /api/orchestrator/runs/{run_id}` - retrieve state, RAG context, and reasoning traces
- `POST /api/orchestrator/runs/{run_id}/approval` - approve, reject, or request changes
- `GET /api/analysis/latest` - latest fused investigation analysis
- `GET /api/review-queue` - human review queue
- `POST /api/review-queue/{evidence_id}` - mark evidence Reviewed, Escalated, or False Positive
- `GET /api/audit-log` - chain-of-custody audit events
- `GET /api/search` - search evidence and findings
- `GET /api/graph` - relationship graph nodes and edges
- `GET /api/timeline` - timeline reconstruction

## Demo Flow

1. Seed the database with `python seed.py`.
2. Open the dashboard and review risk indicators.
3. Upload `backend/data/synthetic_evidence.csv` or `backend/data/synthetic_evidence.json`.
4. Click **Run Orchestrator** and inspect the LangGraph/ReAct trace panel.
5. Approve, reject, or request changes when the workflow reaches its human gate.
6. Review explainable risk reasons in Search and Human Review Queue.
7. Mark a lead Reviewed, Escalated, or False Positive and confirm the Audit Log updates.
8. Explore RAG context, OCR/transcript modules, timeline, Neo4j/React Flow graph, and search.
9. Generate a PDF report from the Reports panel.

## Testing All Modules

Backend smoke checks:

```bash
cd backend
python -m compileall app seed.py
python seed.py
uvicorn app.main:app --reload --port 8000
```

In another terminal:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/api/case
curl http://localhost:8000/api/dashboard
curl -X POST http://localhost:8000/api/orchestrator/run
curl "http://localhost:8000/api/orchestrator/runs?status=pending_approval"
# Use the returned run_id:
curl -X POST http://localhost:8000/api/orchestrator/runs/RUN_ID/approval \
  -H "Content-Type: application/json" \
  -d '{"action":"Approved","reviewer":"demo_investigator","note":"Synthetic demo reviewed."}'
curl http://localhost:8000/api/review-queue
curl http://localhost:8000/api/audit-log
curl "http://localhost:8000/api/search?risk=High"
```

Frontend checks:

```bash
cd frontend
npm install
npm run build
npm run dev
```

MCP smoke checks start each stdio server in a separate terminal:

```bash
cd backend
python -m app.mcp.evidence_server
python -m app.mcp.timeline_server
python -m app.mcp.graph_server
python -m app.mcp.risk_server
```

Manual module walkthrough:

- Dashboard: confirm evidence, high-risk leads, timeline events, and entities populate.
- Case Details: confirm case ID `ACPIA-DEMO-2026-001`, scope, status, and counts show.
- Evidence Upload: upload the included JSON/CSV synthetic files.
- Orchestrator: click **Run Orchestrator** and confirm findings appear.
- Agentic runtime: confirm `LangGraph`, workflow status, and a ReAct trace for every agent appear.
- Human approval: confirm High/Critical output pauses, then approve/reject/request changes.
- RAG: confirm the response contains `retrieved_context`; inspect `backend/data/chroma`.
- Memory: run twice and confirm `memory_summary` reports recalled episodes.
- Neo4j: open `http://localhost:7474` and inspect `Entity` nodes when configured.
- Explainable Risk: confirm risk reason chips appear in Search and Review Queue.
- Human Review: click Reviewed, Escalated, and False Positive on queue items.
- Audit Log: confirm seed/upload/review actions appear with timestamps.
- OCR/Transcript Placeholders: confirm image/audio/video module counts and placeholder findings.
- Graph: confirm React Flow renders connected evidence, devices, IPs, accounts, and locations.
- Timeline: confirm chronological reconstruction appears.
- Reports: click PDF and confirm the summary downloads.

## Deployment

See `deployment/docker-compose.yml` for a containerized local deployment. For hackathon demos, run backend and frontend separately for fastest iteration.

Production hardening checklist:

- Add authentication and role-based access controls
- Encrypt evidence at rest and in transit
- Add audit logging and retention policies
- Replace placeholder synthetic media detection with a vetted model/service
- Add human review workflows and legal hold controls
- Add environment-specific CORS and secrets management

## Data Ethics

ACPIA is designed for demonstration, triage, and workflow prototyping only. It must not be used to process real victim data without appropriate legal authority, safeguards, chain-of-custody controls, and specialist review.
