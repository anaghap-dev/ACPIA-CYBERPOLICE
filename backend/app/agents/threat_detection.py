from app.services.utils import score_risk, normalize_risk

class ThreatDetectionAgent:
    name = "Threat Detection Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            score, reasons = score_risk(record.get("content", ""), record.get("metadata", {}))
            level = normalize_risk(score)
            record["risk_score"] = score
            record["risk_level"] = level
            record["risk_reasons"] = reasons or ["Baseline score assigned from available synthetic evidence metadata."]
            if score >= 35:
                findings.append({
                    "agent": self.name,
                    "evidence_id": record["id"],
                    "title": f"{level} suspicious pattern",
                    "detail": "; ".join(reasons) or "Behavioral signal exceeded baseline",
                    "severity": level,
                    "score": score,
                })
        return findings
