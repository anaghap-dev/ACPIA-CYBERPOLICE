class ImageOCRAgent:
    name = "Image OCR Placeholder Agent"

    async def run(self, records: list[dict]) -> list[dict]:
        findings = []
        for record in records:
            metadata = record.get("metadata", {})
            if metadata.get("media_type") == "image" or record.get("content_type") == "image":
                findings.append({
                    "agent": self.name,
                    "evidence_id": record["id"],
                    "title": "OCR extraction placeholder",
                    "detail": "Image evidence queued for future OCR pipeline. Demo placeholder extracts no real text.",
                    "severity": "Info",
                    "status": "placeholder",
                    "architecture": "Object storage -> OCR worker -> redaction -> extracted_text field -> investigator review",
                })
        return findings
