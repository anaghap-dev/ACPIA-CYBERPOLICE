from app.api.serializers import serialize_doc
from app.db.mongo import db


class MCPToolHub:
    """In-process MCP-compatible tool facade used by the LangGraph workflow."""

    async def evidence_list(self, limit: int = 1000) -> list[dict]:
        docs = await db.evidence.find().sort("timestamp", 1).to_list(limit)
        return [serialize_doc(doc) for doc in docs]

    async def timeline_events(self) -> list[dict]:
        latest = await db.analysis.find_one(sort=[("created_at", -1)])
        return serialize_doc(latest).get("timeline", []) if latest else []

    async def graph_snapshot(self) -> dict:
        latest = await db.analysis.find_one(sort=[("created_at", -1)])
        return serialize_doc(latest).get("graph", {"nodes": [], "edges": []}) if latest else {"nodes": [], "edges": []}

    async def risk_leads(self) -> list[dict]:
        latest = await db.analysis.find_one(sort=[("created_at", -1)])
        return serialize_doc(latest).get("risk_assessment", []) if latest else []


mcp_hub = MCPToolHub()
