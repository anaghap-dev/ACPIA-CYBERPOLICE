class RiskAssessmentAgent:
    name = "Risk Assessment Agent"

    async def run(self, records: list[dict], findings: list[dict]) -> list[dict]:
        leads = []
        for record in sorted(records, key=lambda item: item.get("risk_score", 0), reverse=True):
            leads.append({
                "evidence_id": record["id"],
                "source": record.get("source"),
                "actor": record.get("actor"),
                "risk_level": record.get("risk_level", "Low"),
                "risk_score": record.get("risk_score", 0),
                "risk_reasons": record.get("risk_reasons", []),
                "reason": record.get("content", "")[:120],
            })
        return leads
