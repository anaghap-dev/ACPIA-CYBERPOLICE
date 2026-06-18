import asyncio
import json
from pathlib import Path
from datetime import datetime, timezone
from app.db.mongo import db
from app.services.utils import extract_entities, categorize, score_risk, normalize_risk
from app.api.case import CASE_ID

DATA_PATH = Path(__file__).parent / "data" / "synthetic_evidence.json"

def parse_timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

async def main():
    records = json.loads(DATA_PATH.read_text())
    await db.evidence.delete_many({})
    await db.analysis.delete_many({})
    await db.audit_log.delete_many({})
    enriched = []
    for record in records:
        timestamp = parse_timestamp(record["timestamp"])
        metadata = record.get("metadata", {})
        metadata.setdefault("hour", timestamp.hour)
        text = " ".join([record.get("content", ""), str(metadata)])
        score, reasons = score_risk(record.get("content", ""), metadata)
        enriched.append({
            **record,
            "timestamp": timestamp,
            "metadata": metadata,
            "entities": extract_entities(text),
            "categories": categorize(record.get("content", "")),
            "risk_score": score,
            "risk_level": normalize_risk(score),
            "risk_reasons": reasons or ["Baseline score assigned from available synthetic evidence metadata."],
            "review_status": record.get("review_status", "Pending"),
            "uploaded_at": datetime.now(timezone.utc),
        })
    result = await db.evidence.insert_many(enriched)
    audit_entries = []
    for object_id, record in zip(result.inserted_ids, enriched):
        audit_entries.append({
            "timestamp": datetime.now(timezone.utc),
            "case_id": CASE_ID,
            "actor": "seed_script",
            "action": "Synthetic Evidence Seeded",
            "evidence_id": str(object_id),
            "note": f"Seeded {record['source']} for hackathon demo.",
            "metadata": {"source": record["source"], "content_type": record["content_type"]},
        })
    if audit_entries:
        await db.audit_log.insert_many(audit_entries)
    print(f"Seeded {len(enriched)} synthetic evidence records")

if __name__ == "__main__":
    asyncio.run(main())
