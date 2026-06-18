class TimelineReconstructionAgent:
    name = "Timeline Reconstruction Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        events = []
        for record in sorted(records, key=lambda item: item.get("timestamp", "")):
            events.append({
                "timestamp": record.get("timestamp"),
                "source": record.get("source"),
                "actor": record.get("actor"),
                "risk_level": record.get("risk_level", "Low"),
                "summary": record.get("content", "")[:140],
                "evidence_id": record.get("id"),
            })
        return events
