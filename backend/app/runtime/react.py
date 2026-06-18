from datetime import datetime, timezone
from typing import Any, Awaitable, Callable


AgentCall = Callable[[], Awaitable[Any]]


class ReActExecutor:
    """Runs an agent action while producing an investigator-readable trace."""

    async def execute(
        self,
        agent_name: str,
        objective: str,
        action_name: str,
        call: AgentCall,
        context_count: int = 0,
    ) -> tuple[Any, dict[str, Any]]:
        started = datetime.now(timezone.utc)
        thought = (
            f"Assess the synthetic case state for: {objective}. "
            f"Use {context_count} retrieved context items and avoid unsupported conclusions."
        )
        try:
            result = await call()
            count = len(result) if isinstance(result, (list, dict)) else 1
            observation = f"{action_name} completed and returned {count} structured result items."
            status = "completed"
        except Exception as exc:
            result = []
            observation = f"{action_name} failed safely: {exc}"
            status = "failed"

        trace = {
            "agent": agent_name,
            "objective": objective,
            "steps": [
                {"type": "thought", "content": thought},
                {"type": "action", "tool": action_name, "input": "shared investigation state"},
                {"type": "observation", "content": observation},
            ],
            "status": status,
            "started_at": started,
            "completed_at": datetime.now(timezone.utc),
        }
        return result, trace
