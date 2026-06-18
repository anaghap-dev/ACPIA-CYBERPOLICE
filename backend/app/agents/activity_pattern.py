from collections import Counter, defaultdict

class ActivityPatternAgent:
    name = "Activity Pattern Analysis Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        actor_counts = Counter(record.get("actor") for record in records if record.get("actor"))
        source_counts = Counter(record.get("source") for record in records)
        by_hour = defaultdict(int)
        for record in records:
            hour = record.get("metadata", {}).get("hour")
            if hour is not None:
                by_hour[int(hour)] += 1
        findings = []
        for actor, count in actor_counts.items():
            if count >= 3:
                findings.append({"agent": self.name, "title": "Repeated interaction", "detail": f"{actor} appears in {count} evidence records.", "severity": "Medium"})
        late_count = sum(count for hour, count in by_hour.items() if hour <= 4)
        if late_count:
            findings.append({"agent": self.name, "title": "Unusual timing cluster", "detail": f"{late_count} events occurred between midnight and 04:59.", "severity": "High"})
        if source_counts:
            findings.append({"agent": self.name, "title": "Dominant source", "detail": f"Most frequent source: {source_counts.most_common(1)[0][0]}.", "severity": "Info"})
        return findings
