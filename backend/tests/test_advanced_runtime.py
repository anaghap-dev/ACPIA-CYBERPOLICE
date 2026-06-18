import asyncio
from app.runtime.react import ReActExecutor
from app.services.rag import HashEmbeddingFunction


def test_hash_embeddings_are_deterministic_and_normalized():
    embedder = HashEmbeddingFunction()
    first, second = embedder(["synthetic evidence", "synthetic evidence"])
    assert first == second
    assert abs(sum(value * value for value in first) - 1.0) < 0.000001


def test_react_executor_emits_bounded_trace():
    async def sample_agent():
        return [{"title": "Synthetic finding"}]

    result, trace = asyncio.run(ReActExecutor().execute(
        "Test Agent",
        "Inspect synthetic evidence",
        "mcp://acpia/test",
        sample_agent,
        2,
    ))
    assert result[0]["title"] == "Synthetic finding"
    assert [step["type"] for step in trace["steps"]] == ["thought", "action", "observation"]
    assert trace["status"] == "completed"
