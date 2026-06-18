from mcp.server.fastmcp import FastMCP
from app.mcp.hub import mcp_hub

mcp = FastMCP("ACPIA Evidence MCP")


@mcp.tool()
async def list_evidence(limit: int = 100) -> list[dict]:
    """Return synthetic evidence records available to authorized agents."""
    return await mcp_hub.evidence_list(limit)


if __name__ == "__main__":
    mcp.run()
