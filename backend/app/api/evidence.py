import csv
import hashlib
import io
import json
from datetime import datetime, timezone
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.db.mongo import db
from app.services.utils import extract_entities, categorize, score_risk, normalize_risk
from app.api.serializers import serialize_doc
from app.api.case import write_audit

router = APIRouter(prefix="/api/evidence", tags=["evidence"])

async def enrich_record(record: dict) -> dict:
    text = " ".join([record.get("content", ""), str(record.get("metadata", {}))])
    entities = extract_entities(text)
    categories = categorize(record.get("content", ""))
    score, reasons = score_risk(record.get("content", ""), record.get("metadata", {}))
    record.update({
        "entities": entities,
        "categories": categories,
        "risk_score": score,
        "risk_level": normalize_risk(score),
        "risk_reasons": reasons or ["Baseline score assigned from available synthetic evidence metadata."],
        "review_status": record.get("review_status", "Pending"),
    })
    return record

def parse_timestamp(value):
    if isinstance(value, datetime):
        return value
    if not value:
        return datetime.now(timezone.utc)
    return datetime.fromisoformat(str(value).replace("Z", "+00:00"))

@router.get("")
async def list_evidence():
    docs = await db.evidence.find().sort("timestamp", -1).to_list(500)
    return [serialize_doc(doc) for doc in docs]

@router.post("/upload")
async def upload_evidence(file: UploadFile = File(...)):
    raw = await file.read()
    file_hash = hashlib.sha256(raw).hexdigest()
    name = file.filename.lower()
    if name.endswith(".json"):
        data = json.loads(raw.decode("utf-8"))
        rows = data if isinstance(data, list) else data.get("records", [])
    elif name.endswith(".csv"):
        rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    else:
        raise HTTPException(status_code=400, detail="Only JSON and CSV files are supported")

    records = []
    for row in rows:
        metadata = row.get("metadata", {})
        if isinstance(metadata, str):
            try:
                metadata = json.loads(metadata)
            except json.JSONDecodeError:
                metadata = {"raw_metadata": metadata}
        metadata = dict(metadata)
        field_aliases = {
            "device": row.get("device_id") or row.get("device"),
            "ip": row.get("ip_address") or row.get("ip"),
            "location": row.get("location"),
            "account": row.get("user") or row.get("account"),
            "external_evidence_id": row.get("evidence_id"),
        }
        for key, value in field_aliases.items():
            if value not in (None, "") and key not in metadata:
                metadata[key] = value
        timestamp = parse_timestamp(row.get("timestamp"))
        if "hour" not in metadata:
            metadata["hour"] = timestamp.hour
        record = {
            "source": row.get("source", file.filename),
            "content_type": row.get("content_type", "message"),
            "timestamp": timestamp,
            "actor": row.get("actor") or row.get("account") or row.get("user"),
            "content": row.get("content") or row.get("message", ""),
            "metadata": metadata,
            "integrity": {
                "algorithm": "SHA-256",
                "hash": file_hash,
                "status": "Verified",
                "original_filename": file.filename,
            },
            "uploaded_at": datetime.now(timezone.utc),
        }
        records.append(await enrich_record(record))
    if records:
        result = await db.evidence.insert_many(records)
        for object_id, record in zip(result.inserted_ids, records):
            await write_audit(
                action="Evidence Uploaded",
                evidence_id=str(object_id),
                actor="demo_uploader",
                note=f"Uploaded from {file.filename}",
                metadata={
                    "source": record.get("source"),
                    "content_type": record.get("content_type"),
                    "sha256": file_hash,
                    "integrity_status": "Verified",
                },
            )
    return {
        "inserted": len(records),
        "filename": file.filename,
        "integrity": {
            "algorithm": "SHA-256",
            "hash": file_hash,
            "status": "Verified",
        },
    }
