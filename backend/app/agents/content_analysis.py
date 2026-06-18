from app.services.utils import categorize

class ContentAnalysisAgent:
    name = "Content Analysis Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            categories = categorize(record.get("content", ""))
            record["categories"] = categories
            findings.append({
                "agent": self.name,
                "evidence_id": record["id"],
                "title": "Content categorized",
                "detail": f"Assigned categories: {', '.join(categories)}",
                "severity": "Info",
            })
        return findings
