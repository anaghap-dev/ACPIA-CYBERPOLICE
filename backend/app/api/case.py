from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.mongo import db
from app.api.serializers import serialize_doc

router = APIRouter(prefix="/api", tags=["case-review-audit"])

CASE_ID = "ACPIA-DEMO-2026-001"

class ReviewAction(BaseModel):
    action: str
    reviewer: str = "demo_investigator"
    note: str = ""

async def write_audit(action: str, evidence_id: str | None = None, actor: str = "system", note: str = "", metadata: dict | None = None):
    entry = {
        "timestamp": datetime.now(timezone.utc),
        "case_id": CASE_ID,
        "actor": actor,
        "action": action,
        "evidence_id": evidence_id,
        "note": note,
        "metadata": metadata or {},
    }
    await db.audit_log.insert_one(entry)
    return entry

@router.get("/case")
async def case_details():
    evidence = await db.evidence.find().to_list(1000)
    latest = await db.analysis.find_one(sort=[("created_at", -1)])
    review_counts = {
        status: sum(1 for item in evidence if item.get("review_status", "Pending") == status)
        for status in ["Pending", "Reviewed", "Escalated", "False Positive"]
    }
    high_priority = [item for item in evidence if item.get("risk_level") in {"High", "Critical"}]
    return {
        "case_id": CASE_ID,
        "title": "Synthetic Cross-Source Online Safety Investigation",
        "classification": "Cyber-police hackathon demo - synthetic data only",
        "status": "Active Demo",
        "lead_unit": "Digital Safety Analysis Cell",
        "opened_at": "2026-06-10T09:00:00+05:30",
        "last_activity_at": max([item.get("timestamp") for item in evidence], default=None),
        "summary": latest.get("summary") if latest else "Seed or upload synthetic evidence, then run the orchestrator to generate fused intelligence.",
        "scope": [
            "Correlate synthetic accounts, devices, IPs, and locations across uploaded evidence.",
            "Prioritize high-risk leads with explainable AI reasons for human review.",
            "Maintain chain-of-custody events for demo evidence operations.",
        ],
        "counts": {
            "evidence": len(evidence),
            "high_priority": len(high_priority),
            "findings": len(latest.get("findings", [])) if latest else 0,
            "entities": sum(len(values) for values in (latest.get("entities", {}) if latest else {}).values()),
        },
        "review_counts": review_counts,
    }

@router.get("/review-queue")
async def review_queue():
    docs = await db.evidence.find({"risk_level": {"$in": ["Medium", "High", "Critical"]}}).sort("risk_score", -1).to_list(500)
    return [serialize_doc(doc) for doc in docs]

@router.post("/review-queue/{evidence_id}")
async def update_review(evidence_id: str, payload: ReviewAction):
    allowed = {"Reviewed", "Escalated", "False Positive"}
    if payload.action not in allowed:
        raise HTTPException(status_code=400, detail=f"Action must be one of: {', '.join(sorted(allowed))}")
    result = await db.evidence.update_one({"_id": ObjectId(evidence_id)}, {"$set": {
        "review_status": payload.action,
        "reviewed_by": payload.reviewer,
        "review_note": payload.note,
        "reviewed_at": datetime.now(timezone.utc),
    }})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Evidence not found")
    await write_audit(
        action=f"Human Review: {payload.action}",
        evidence_id=evidence_id,
        actor=payload.reviewer,
        note=payload.note,
        metadata={"review_status": payload.action},
    )
    doc = await db.evidence.find_one({"_id": ObjectId(evidence_id)})
    return serialize_doc(doc)

@router.get("/audit-log")
async def audit_log():
    docs = await db.audit_log.find().sort("timestamp", -1).to_list(500)
    return [serialize_doc(doc) for doc in docs]
