from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.mongo import db
from app.api.dashboard import router as dashboard_router
from app.api.evidence import router as evidence_router
from app.api.orchestrator import router as orchestrator_router
from app.api.search import router as search_router
from app.api.case import router as case_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.evidence.create_index("timestamp")
    await db.evidence.create_index("source")
    await db.evidence.create_index("risk_level")
    await db.evidence.create_index("review_status")
    await db.audit_log.create_index("timestamp")
    await db.audit_log.create_index("case_id")
    await db.analysis.create_index("run_id", unique=True, sparse=True)
    await db.analysis.create_index("workflow_status")
    await db.agent_memory.create_index([("case_id", 1), ("agent", 1), ("created_at", -1)])
    yield

app = FastAPI(title="ACPIA API", version="1.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "ACPIA"}

app.include_router(dashboard_router)
app.include_router(evidence_router)
app.include_router(orchestrator_router)
app.include_router(search_router)
app.include_router(case_router)
