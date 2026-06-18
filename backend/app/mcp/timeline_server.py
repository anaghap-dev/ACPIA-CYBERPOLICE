from mcp.server.fastmcp import FastMCP
from app.mcp.hub import mcp_hub

mcp = FastMCP("ACPIA Timeline MCP")


@mcp.tool()
async def get_timeline() -> list[dict]:
    """Return the latest reconstructed synthetic investigation timeline."""
    return await mcp_hub.timeline_events()


if __name__ == "__main__":
    mcp.run()
