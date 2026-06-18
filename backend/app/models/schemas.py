from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, Field

class EvidenceIn(BaseModel):
    source: str
    content_type: str = "message"
    timestamp: datetime
    actor: Optional[str] = None
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)

class EvidenceRecord(EvidenceIn):
    id: str
    risk_level: str = "Low"
    categories: list[str] = Field(default_factory=list)
    entities: dict[str, list[str]] = Field(default_factory=dict)

class AnalysisResult(BaseModel):
    id: str
    created_at: datetime
    summary: str
    findings: list[dict[str, Any]]
    entities: dict[str, list[str]]
    graph: dict[str, Any]
    timeline: list[dict[str, Any]]
    risk_assessment: list[dict[str, Any]]
    recommendations: list[str]
