from collections import defaultdict
from datetime import datetime, timezone


def build_connection_alerts(evidence: list[dict], limit: int = 12) -> list[dict]:
    index = defaultdict(list)
    for item in evidence:
        metadata = item.get("metadata", {})
        values = {
            "device": metadata.get("device"),
            "IP address": metadata.get("ip"),
            "account": metadata.get("account"),
            "location": metadata.get("location"),
        }
        for entity_type, entity_value in values.items():
            if entity_value:
                index[(entity_type, str(entity_value))].append(item)

    alerts = []
    for (entity_type, value), records in index.items():
        sources = sorted({str(item.get("source", "unknown")) for item in records})
        actors = sorted({str(item.get("actor")) for item in records if item.get("actor")})
        if len(records) < 2 or len(sources) < 2:
            continue
        timestamps = []
        for item in records:
            timestamp = item.get("timestamp")
            if isinstance(timestamp, datetime):
                timestamps.append(
                    timestamp.replace(tzinfo=timezone.utc)
                    if timestamp.tzinfo is None else timestamp.astimezone(timezone.utc)
                )
        timestamps.sort()
        time_span_minutes = None
        if len(timestamps) >= 2:
            time_span_minutes = round((timestamps[-1] - timestamps[0]).total_seconds() / 60)
        alerts.append({
            "type": entity_type,
            "value": value,
            "record_count": len(records),
            "sources": sources,
            "actors": actors,
            "time_span_minutes": time_span_minutes,
            "evidence_ids": [str(item.get("_id", item.get("id", ""))) for item in records],
            "priority": min(100, 35 + len(records) * 10 + len(sources) * 8),
            "summary": (
                f"{value} links {len(records)} records across "
                f"{', '.join(sources)}."
            ),
        })
    return sorted(alerts, key=lambda item: (item["priority"], item["record_count"]), reverse=True)[:limit]


def build_case_briefing(evidence: list[dict], latest: dict | None, alerts: list[dict]) -> dict:
    high_priority = [
        item for item in evidence if item.get("risk_level") in {"High", "Critical"}
    ]
    hours = [item.get("metadata", {}).get("hour") for item in evidence]
    hour_counts = defaultdict(int)
    for hour in hours:
        if isinstance(hour, int):
            hour_counts[hour] += 1
    peak_hour = max(hour_counts, key=hour_counts.get) if hour_counts else None
    top_lead = max(evidence, key=lambda item: item.get("risk_score", 0), default=None)
    top_connection = alerts[0] if alerts else None
    actions = []
    if top_lead:
        actions.append(
            f"Review {top_lead.get('source', 'the highest-risk source')} "
            f"({top_lead.get('risk_level', 'Low')} {top_lead.get('risk_score', 0)})."
        )
    if top_connection:
        actions.append(
            f"Validate ownership and usage of shared {top_connection['type']} "
            f"{top_connection['value']}."
        )
    actions.append("Confirm all AI-prioritized links with independent investigative evidence.")
    return {
        "headline": (
            f"{len(evidence)} records analyzed, {len(high_priority)} priority leads, "
            f"and {len(alerts)} cross-source connections identified."
        ),
        "summary": latest.get("summary") if latest else "Run the orchestrator to generate fused intelligence.",
        "peak_activity": (
            f"Peak recorded activity begins around {peak_hour:02d}:00."
            if peak_hour is not None else "No activity window is available."
        ),
        "top_connection": top_connection,
        "top_lead": {
            "source": top_lead.get("source"),
            "actor": top_lead.get("actor"),
            "risk_level": top_lead.get("risk_level", "Low"),
            "risk_score": top_lead.get("risk_score", 0),
        } if top_lead else None,
        "recommended_actions": actions,
    }
