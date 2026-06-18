import re
from collections import defaultdict

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}")
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
DEVICE_RE = re.compile(r"\b(?:DEV|PHONE|LAPTOP|CAM|ROUTER)-?[A-Z0-9-]+\b", re.I)
NAME_RE = re.compile(r"\b(?:Alex|Jordan|Taylor|Morgan|Riley|Casey|Sam)\s(?:Stone|Vale|Reed|Quinn|Park|Shaw|Blake)\b")
LOCATION_RE = re.compile(r"\b(?:Metro Mall|North Station|Harbor Cafe|Civic Park|Old Market|Riverfront Arcade)\b", re.I)

RISK_KEYWORDS = {
    "Critical": ["meet tonight", "delete logs", "drop location", "new device", "cash only"],
    "High": ["off platform", "encrypted", "private channel", "burner", "proxy"],
    "Medium": ["repeat contact", "late night", "unknown account", "vpn", "alias"],
}

CATEGORY_KEYWORDS = {
    "coordination": ["meet", "location", "station", "mall", "cafe"],
    "evasion": ["delete", "proxy", "vpn", "burner", "encrypted"],
    "identity": ["alias", "account", "email", "device"],
    "financial": ["cash", "wallet", "payment"],
}

def normalize_risk(score: int) -> str:
    if score >= 85:
        return "Critical"
    if score >= 65:
        return "High"
    if score >= 35:
        return "Medium"
    return "Low"

def extract_entities(text: str) -> dict[str, list[str]]:
    found = {
        "names": NAME_RE.findall(text),
        "emails": EMAIL_RE.findall(text),
        "phones": PHONE_RE.findall(text),
        "ips": IP_RE.findall(text),
        "devices": DEVICE_RE.findall(text),
        "locations": LOCATION_RE.findall(text),
    }
    return {k: sorted(set(v)) for k, v in found.items()}

def categorize(text: str) -> list[str]:
    lower = text.lower()
    categories = [cat for cat, keys in CATEGORY_KEYWORDS.items() if any(k in lower for k in keys)]
    return categories or ["general"]

def score_risk(text: str, metadata: dict) -> tuple[int, list[str]]:
    lower = text.lower()
    score = 15
    reasons = []
    for level, keys in RISK_KEYWORDS.items():
        for key in keys:
            if key in lower:
                score += {"Critical": 25, "High": 18, "Medium": 10}[level]
                reasons.append(f"Keyword signal: {key}")
    if metadata.get("hour") in list(range(0, 5)):
        score += 10
        reasons.append("Unusual late-night timing")
    if metadata.get("source_reliability") == "low":
        score -= 5
    return min(score, 100), reasons

def merge_entities(records: list[dict]) -> dict[str, list[str]]:
    merged = defaultdict(set)
    for record in records:
        for key, values in record.get("entities", {}).items():
            for value in values:
                merged[key].add(value)
    return {key: sorted(values) for key, values in merged.items()}
