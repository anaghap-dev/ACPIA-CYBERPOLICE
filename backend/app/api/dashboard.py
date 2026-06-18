from fastapi import APIRouter
from app.db.mongo import db
from app.api.serializers import serialize_doc
from app.services.case_insights import build_case_briefing, build_connection_alerts

router = APIRouter(prefix="/api", tags=["dashboard"])

@router.get("/dashboard")
async def dashboard():
    evidence = await db.evidence.find().to_list(1000)
    latest = await db.analysis.find_one(sort=[("created_at", -1)])
    high_risk = [item for item in evidence if item.get("risk_level") in {"High", "Critical"}]
    entity_values = set()
    for item in evidence:
        for values in item.get("entities", {}).values():
            entity_values.update(values)
    return {
        "total_evidence": len(evidence),
        "high_risk_leads": len(high_risk),
        "timeline_events": len(latest.get("timeline", [])) if latest else len(evidence),
        "connected_entities": len(entity_values),
        "risk_breakdown": {
            level: sum(1 for item in evidence if item.get("risk_level") == level)
            for level in ["Low", "Medium", "High", "Critical"]
        },
    }

@router.get("/analysis/latest")
async def latest_analysis():
    doc = await db.analysis.find_one(sort=[("created_at", -1)])
    return serialize_doc(doc) if doc else None

@router.get("/connection-alerts")
async def connection_alerts():
    evidence = await db.evidence.find().to_list(1000)
    return build_connection_alerts(evidence)

@router.get("/case-briefing")
async def case_briefing():
    evidence = await db.evidence.find().to_list(1000)
    latest = await db.analysis.find_one(sort=[("created_at", -1)])
    alerts = build_connection_alerts(evidence)
    return build_case_briefing(evidence, latest, alerts)
