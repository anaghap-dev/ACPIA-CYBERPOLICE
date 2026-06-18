from datetime import datetime, timezone
from uuid import uuid4

from app.agents.activity_pattern import ActivityPatternAgent
from app.agents.content_analysis import ContentAnalysisAgent
from app.agents.entity_extraction import EntityExtractionAgent
from app.agents.image_ocr import ImageOCRAgent
from app.agents.intelligence_fusion import IntelligenceFusionAgent
from app.agents.metadata_mapping import MetadataMappingAgent
from app.agents.risk_assessment import RiskAssessmentAgent
from app.agents.source_correlation import SourceCorrelationAgent
from app.agents.synthetic_media import SyntheticMediaDetectionAgent
from app.agents.threat_detection import ThreatDetectionAgent
from app.agents.timeline import TimelineReconstructionAgent
from app.agents.transcript_analysis import TranscriptAnalysisAgent
from app.core.config import settings
from app.runtime.react import ReActExecutor
from app.runtime.state import InvestigationState
from app.services.knowledge_graph import knowledge_graph_service
from app.services.memory import memory_service
from app.services.rag import rag_service
from app.services.utils import merge_entities

try:
    from langgraph.graph import END, START, StateGraph
except ImportError:
    END = START = StateGraph = None


class AgentOrchestrator:
    def __init__(self):
        self.react = ReActExecutor()
        self.entity_agent = EntityExtractionAgent()
        self.content_agent = ContentAnalysisAgent()
        self.threat_agent = ThreatDetectionAgent()
        self.correlation_agent = SourceCorrelationAgent()
        self.metadata_agent = MetadataMappingAgent()
        self.timeline_agent = TimelineReconstructionAgent()
        self.activity_agent = ActivityPatternAgent()
        self.media_agent = SyntheticMediaDetectionAgent()
        self.ocr_agent = ImageOCRAgent()
        self.transcript_agent = TranscriptAnalysisAgent()
        self.risk_agent = RiskAssessmentAgent()
        self.fusion_agent = IntelligenceFusionAgent()
        self.workflow = self._build_workflow() if StateGraph else None

    async def _run_agent(self, state: InvestigationState, agent, objective: str, target: str = "findings") -> dict:
        memories = await memory_service.recall(state["case_id"], agent.name)
        state.setdefault("agent_memory", {})[agent.name] = memories

        async def call():
            if agent is self.risk_agent:
                return await agent.run(state["records"], state["findings"])
            if agent is self.fusion_agent:
                return await agent.run(state["records"], state["findings"], state["risk_assessment"])
            return await agent.run(state["records"])

        result, trace = await self.react.execute(
            agent.name,
            objective,
            f"mcp://acpia/{agent.name.lower().replace(' ', '-')}",
            call,
            len(state.get("retrieved_context", [])),
        )
        await memory_service.remember(state["case_id"], state["run_id"], agent.name, trace)
        traces = [*state.get("reasoning_traces", []), trace]
        update = {"reasoning_traces": traces, "agent_memory": state["agent_memory"]}
        if target == "findings":
            update["findings"] = [*state.get("findings", []), *result]
        else:
            if not isinstance(result, dict) and target in {"graph", "fusion"}:
                result = {}
            update[target] = result
        return update

    async def _retrieve(self, state: InvestigationState) -> dict:
        indexed = rag_service.index(state["records"])
        context = rag_service.retrieve(
            "cross-source suspicious behavior repeated contact account device location",
            limit=6,
        )
        return {
            "retrieved_context": context,
            "reasoning_traces": [*state.get("reasoning_traces", []), {
                "agent": "RAG Context Agent",
                "objective": "Retrieve relevant synthetic evidence context",
                "steps": [
                    {"type": "thought", "content": "Index evidence and retrieve semantically related context before analysis."},
                    {"type": "action", "tool": "chromadb.query", "input": "synthetic investigation query"},
                    {"type": "observation", "content": f"Indexed {indexed} and retrieved {len(context)} evidence chunks."},
                ],
                "status": "completed" if rag_service.collection else "fallback",
                "completed_at": datetime.now(timezone.utc),
            }],
        }

    async def _knowledge_graph(self, state: InvestigationState) -> dict:
        sync = await knowledge_graph_service.sync(state.get("graph", {}))
        graph = dict(state.get("graph", {}))
        graph["neo4j_sync"] = sync
        return {"graph": graph}

    async def _approval_gate(self, state: InvestigationState) -> dict:
        levels = ["Low", "Medium", "High", "Critical"]
        threshold = levels.index(settings.approval_risk_threshold)
        gated = any(
            levels.index(lead.get("risk_level", "Low")) >= threshold
            for lead in state.get("risk_assessment", [])
        )
        required = settings.require_human_approval and gated
        return {
            "workflow_status": "pending_approval" if required else "completed",
            "approval": {
                "required": required,
                "status": "pending" if required else "not_required",
                "reason": "High-impact leads require investigator authorization." if required else "Risk threshold not reached.",
            },
        }

    def _build_workflow(self):
        builder = StateGraph(InvestigationState)
        builder.add_node("rag_retrieval", self._retrieve)
        stages = [
            ("entity_extraction", self.entity_agent, "Extract entities with source attribution", "findings"),
            ("content_analysis", self.content_agent, "Categorize synthetic evidence content", "findings"),
            ("threat_detection", self.threat_agent, "Identify suspicious patterns and indicators", "findings"),
            ("source_correlation", self.correlation_agent, "Correlate entities across evidence sources", "findings"),
            ("activity_pattern", self.activity_agent, "Detect repeated or unusual activity", "findings"),
            ("synthetic_media", self.media_agent, "Triage potential synthetic media", "findings"),
            ("image_ocr", self.ocr_agent, "Extract text from eligible image evidence", "findings"),
            ("transcript_analysis", self.transcript_agent, "Analyze eligible audio and video transcripts", "findings"),
            ("metadata_mapping", self.metadata_agent, "Map devices, IPs, accounts, and locations", "graph"),
            ("timeline_reconstruction", self.timeline_agent, "Reconstruct the event chronology", "timeline"),
            ("risk_assessment_agent", self.risk_agent, "Prioritize leads with explainable risk factors", "risk_assessment"),
            ("intelligence_fusion", self.fusion_agent, "Fuse all findings into an investigator summary", "fusion"),
        ]
        for node_name, agent, objective, target in stages:
            async def node(state, selected=agent, goal=objective, output=target):
                return await self._run_agent(state, selected, goal, output)
            builder.add_node(node_name, node)
        builder.add_node("knowledge_graph", self._knowledge_graph)
        builder.add_node("human_approval", self._approval_gate)

        ordered = ["rag_retrieval", *[stage[0] for stage in stages], "knowledge_graph", "human_approval"]
        builder.add_edge(START, ordered[0])
        for current, following in zip(ordered, ordered[1:]):
            builder.add_edge(current, following)
        builder.add_edge(ordered[-1], END)
        return builder.compile()

    async def _run_fallback(self, state: InvestigationState) -> InvestigationState:
        updates = await self._retrieve(state)
        state.update(updates)
        stages = [
            (self.entity_agent, "Extract entities with source attribution", "findings"),
            (self.content_agent, "Categorize synthetic evidence content", "findings"),
            (self.threat_agent, "Identify suspicious patterns and indicators", "findings"),
            (self.correlation_agent, "Correlate entities across evidence sources", "findings"),
            (self.activity_agent, "Detect repeated or unusual activity", "findings"),
            (self.media_agent, "Triage potential synthetic media", "findings"),
            (self.ocr_agent, "Extract text from eligible image evidence", "findings"),
            (self.transcript_agent, "Analyze eligible audio and video transcripts", "findings"),
            (self.metadata_agent, "Map devices, IPs, accounts, and locations", "graph"),
            (self.timeline_agent, "Reconstruct the event chronology", "timeline"),
            (self.risk_agent, "Prioritize leads with explainable risk factors", "risk_assessment"),
            (self.fusion_agent, "Fuse all findings into an investigator summary", "fusion"),
        ]
        for agent, objective, target in stages:
            state.update(await self._run_agent(state, agent, objective, target))
        state.update(await self._knowledge_graph(state))
        state.update(await self._approval_gate(state))
        return state

    async def run(self, evidence_records: list[dict]) -> dict:
        state: InvestigationState = {
            "case_id": "ACPIA-DEMO-2026-001",
            "run_id": str(uuid4()),
            "records": [dict(record) for record in evidence_records],
            "findings": [],
            "reasoning_traces": [],
            "retrieved_context": [],
            "agent_memory": {},
            "errors": [],
        }
        final = await self.workflow.ainvoke(state) if self.workflow else await self._run_fallback(state)
        fusion = final.get("fusion", {})
        return {
            "case_id": final["case_id"],
            "run_id": final["run_id"],
            "created_at": datetime.now(timezone.utc),
            "workflow_engine": "LangGraph" if self.workflow else "sequential-fallback",
            "workflow_status": final.get("workflow_status", "completed"),
            "approval": final.get("approval", {}),
            "summary": fusion.get("summary", ""),
            "findings": final.get("findings", []),
            "entities": merge_entities(final["records"]),
            "graph": final.get("graph", {"nodes": [], "edges": []}),
            "timeline": final.get("timeline", []),
            "risk_assessment": final.get("risk_assessment", []),
            "recommendations": fusion.get("recommendations", []),
            "reasoning_traces": final.get("reasoning_traces", []),
            "retrieved_context": final.get("retrieved_context", []),
            "memory_summary": {
                agent: len(items) for agent, items in final.get("agent_memory", {}).items()
            },
            "enriched_records": final["records"],
        }


orchestrator = AgentOrchestrator()
