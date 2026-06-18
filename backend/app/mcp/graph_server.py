from mcp.server.fastmcp import FastMCP
from app.mcp.hub import mcp_hub

mcp = FastMCP("ACPIA Graph MCP")


@mcp.tool()
async def get_relationship_graph() -> dict:
    """Return nodes and edges from the latest synthetic case graph."""
    return await mcp_hub.graph_snapshot()


if __name__ == "__main__":
    mcp.run()
