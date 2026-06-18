from fastapi import APIRouter, Query
from app.db.mongo import db
from app.api.serializers import serialize_doc

router = APIRouter(prefix="/api", tags=["search"])

@router.get("/search")
async def search(q: str = "", entity: str = "", source: str = "", risk: str = "", date: str = ""):
    docs = [serialize_doc(doc) for doc in await db.evidence.find().sort("timestamp", -1).to_list(1000)]
    results = []
    for doc in docs:
        haystack = " ".join([doc.get("content", ""), doc.get("source", ""), str(doc.get("entities", {})), str(doc.get("metadata", {}))]).lower()
        if q and q.lower() not in haystack:
            continue
        entity_haystack = " ".join([
            str(doc.get("entities", {})),
            str(doc.get("metadata", {})),
            str(doc.get("actor", "")),
        ]).lower()
        if entity and entity.lower() not in entity_haystack:
            continue
        if source and source.lower() not in doc.get("source", "").lower():
            continue
        if risk and risk.lower() != doc.get("risk_level", "").lower():
            continue
        if date and not str(doc.get("timestamp", "")).startswith(date):
            continue
        results.append(doc)
    return results

@router.get("/graph")
async def graph():
    latest = await db.analysis.find_one(sort=[("created_at", -1)])
    return latest.get("graph", {"nodes": [], "edges": []}) if latest else {"nodes": [], "edges": []}

@router.get("/timeline")
async def timeline():
    latest = await db.analysis.find_one(sort=[("created_at", -1)])
    if latest:
        return latest.get("timeline", [])
    docs = [serialize_doc(doc) for doc in await db.evidence.find().sort("timestamp", 1).to_list(1000)]
    return [{"timestamp": doc.get("timestamp"), "source": doc.get("source"), "actor": doc.get("actor"), "risk_level": doc.get("risk_level"), "summary": doc.get("content", "")[:140]} for doc in docs]
