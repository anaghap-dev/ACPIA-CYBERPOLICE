from app.services.utils import extract_entities

class EntityExtractionAgent:
    name = "Entity Extraction Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            entities = extract_entities(" ".join([record.get("content", ""), str(record.get("metadata", {}))]))
            record["entities"] = entities
            count = sum(len(values) for values in entities.values())
            findings.append({
                "agent": self.name,
                "evidence_id": record["id"],
                "title": "Entities extracted",
                "detail": f"Extracted {count} entities across names, contacts, IPs, devices, and locations.",
                "severity": "Info",
            })
        return findings
