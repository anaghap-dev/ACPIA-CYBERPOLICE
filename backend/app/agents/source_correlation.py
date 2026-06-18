from collections import defaultdict

class SourceCorrelationAgent:
    name = "Source Correlation Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        entity_sources = defaultdict(set)
        for record in records:
            for values in record.get("entities", {}).values():
                for value in values:
                    entity_sources[value].add(record.get("source", "unknown"))
        findings = []
        for entity, sources in entity_sources.items():
            if len(sources) > 1:
                findings.append({
                    "agent": self.name,
                    "title": "Cross-source entity match",
                    "detail": f"{entity} appears across {len(sources)} sources: {', '.join(sorted(sources))}.",
                    "severity": "Medium",
                    "entity": entity,
                })
        return findings
