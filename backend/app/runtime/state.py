from typing import Any, TypedDict


class InvestigationState(TypedDict, total=False):
    case_id: str
    run_id: str
    records: list[dict[str, Any]]
    findings: list[dict[str, Any]]
    reasoning_traces: list[dict[str, Any]]
    retrieved_context: list[dict[str, Any]]
    graph: dict[str, Any]
    timeline: list[dict[str, Any]]
    risk_assessment: list[dict[str, Any]]
    fusion: dict[str, Any]
    agent_memory: dict[str, list[dict[str, Any]]]
    workflow_status: str
    approval: dict[str, Any]
    errors: list[str]
