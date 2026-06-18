from app.services.gemini import gemini_service

class IntelligenceFusionAgent:
    name = "Intelligence Fusion Agent"

    async def run(self, records: list[dict], findings: list[dict], risk_assessment: list[dict]) -> dict:
        critical = [lead for lead in risk_assessment if lead["risk_level"] in {"Critical", "High"}]
        fallback = (
            f"ACPIA fused {len(records)} synthetic evidence records and {len(findings)} agent findings. "
            f"{len(critical)} high-priority leads require investigator review."
        )
        prompt = "Summarize this synthetic cyber-police investigation for a hackathon demo. " + str({
            "record_count": len(records),
            "top_leads": critical[:5],
            "findings": findings[:10],
        })
        summary = await gemini_service.summarize(prompt, fallback)
        recommendations = [
            "Prioritize Critical and High leads for human review.",
            "Validate cross-source entity matches before escalation.",
            "Preserve chain-of-custody metadata for uploaded evidence.",
            "Route media items to the synthetic media verification module.",
        ]
        return {"summary": summary, "recommendations": recommendations}
