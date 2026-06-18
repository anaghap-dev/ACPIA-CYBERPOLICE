class SyntheticMediaDetectionAgent:
    name = "Synthetic Media Detection Module"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            media = record.get("metadata", {}).get("media_type")
            if media in {"image", "audio", "video"}:
                findings.append({
                    "agent": self.name,
                    "evidence_id": record["id"],
                    "title": "Synthetic media check queued",
                    "detail": f"{media.title()} evidence requires specialist model verification. Placeholder confidence: 0.42.",
                    "severity": "Info",
                    "status": "placeholder",
                })
        return findings
