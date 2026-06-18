from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.mongo import db
from app.agents.orchestrator import orchestrator
from app.api.serializers import serialize_doc
from app.api.case import write_audit
from app.mcp.hub import mcp_hub

router = APIRouter(prefix="/api/orchestrator", tags=["orchestrator"])

class ApprovalAction(BaseModel):
    action: str
    reviewer: str = "demo_investigator"
    note: str = ""

@router.post("/run")
async def run_orchestrator():
    docs = await db.evidence.find().sort("timestamp", 1).to_list(1000)
    records = await mcp_hub.evidence_list(1000)
    result = await orchestrator.run(records)
    enriched = result.pop("enriched_records")
    object_ids_by_public_id = {str(doc["_id"]): doc["_id"] for doc in docs}
    for record in enriched:
        object_id = object_ids_by_public_id.get(record["id"])
        if object_id:
            await db.evidence.update_one({"_id": object_id}, {"$set": {
                "entities": record.get("entities", {}),
                "categories": record.get("categories", []),
                "risk_score": record.get("risk_score", 0),
                "risk_level": record.get("risk_level", "Low"),
                "risk_reasons": record.get("risk_reasons", []),
            }})
    inserted = await db.analysis.insert_one(result)
    result["id"] = str(inserted.inserted_id)
    return serialize_doc(result)

@router.get("/runs")
async def list_runs(status: str | None = None):
    query = {"workflow_status": status} if status else {}
    docs = await db.analysis.find(query).sort("created_at", -1).to_list(100)
    return [serialize_doc(doc) for doc in docs]

@router.get("/runs/{run_id}")
async def get_run(run_id: str):
    doc = await db.analysis.find_one({"run_id": run_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Workflow run not found")
    return serialize_doc(doc)

@router.post("/runs/{run_id}/approval")
async def approve_run(run_id: str, payload: ApprovalAction):
    allowed = {"Approved", "Rejected", "Changes Requested"}
    if payload.action not in allowed:
        raise HTTPException(status_code=400, detail=f"Action must be one of: {', '.join(sorted(allowed))}")
    status = "completed" if payload.action == "Approved" else (
        "rejected" if payload.action == "Rejected" else "changes_requested"
    )
    approval = {
        "required": True,
        "status": payload.action.lower().replace(" ", "_"),
        "reviewer": payload.reviewer,
        "note": payload.note,
        "reviewed_at": datetime.now(timezone.utc),
    }
    result = await db.analysis.update_one(
        {"run_id": run_id},
        {"$set": {"workflow_status": status, "approval": approval}},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Workflow run not found")
    await write_audit(
        action=f"Agent Workflow: {payload.action}",
        actor=payload.reviewer,
        note=payload.note,
        metadata={"run_id": run_id, "workflow_status": status},
    )
    doc = await db.analysis.find_one({"run_id": run_id})
    return serialize_doc(doc)
