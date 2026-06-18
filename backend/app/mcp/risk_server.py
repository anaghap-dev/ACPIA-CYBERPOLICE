from mcp.server.fastmcp import FastMCP
from app.mcp.hub import mcp_hub

mcp = FastMCP("ACPIA Risk Assessment MCP")


@mcp.tool()
async def get_prioritized_leads() -> list[dict]:
    """Return explainable risk-ranked leads for human review."""
    return await mcp_hub.risk_leads()


if __name__ == "__main__":
    mcp.run()
