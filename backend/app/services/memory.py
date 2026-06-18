from datetime import datetime, timezone
from app.db.mongo import db


class AgentMemoryService:
    async def recall(self, case_id: str, agent_name: str, limit: int = 5) -> list[dict]:
        cursor = db.agent_memory.find(
            {"case_id": case_id, "agent": agent_name},
            {"_id": 0},
        ).sort("created_at", -1).limit(limit)
        return await cursor.to_list(limit)

    async def remember(self, case_id: str, run_id: str, agent_name: str, trace: dict) -> None:
        await db.agent_memory.insert_one({
            "case_id": case_id,
            "run_id": run_id,
            "agent": agent_name,
            "summary": trace["steps"][-1]["content"],
            "status": trace["status"],
            "created_at": datetime.now(timezone.utc),
        })


memory_service = AgentMemoryService()
