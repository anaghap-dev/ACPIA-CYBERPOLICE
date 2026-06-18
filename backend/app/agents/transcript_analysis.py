class TranscriptAnalysisAgent:
    name = "Audio/Video Transcript Placeholder Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            metadata = record.get("metadata", {})
            if metadata.get("media_type") in {"audio", "video"} or record.get("content_type") in {"audio", "video"}:
                findings.append({
                    "agent": self.name,
                    "evidence_id": record["id"],
                    "title": "Transcript analysis placeholder",
                    "detail": "Media evidence queued for future speech-to-text, speaker diarization, and transcript risk analysis.",
                    "severity": "Info",
                    "status": "placeholder",
                    "architecture": "Media intake -> transcription -> diarization -> entity extraction -> risk review",
                })
        return findings
