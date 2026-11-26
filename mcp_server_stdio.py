from datetime import datetime
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("data-tool-mcp")

@mcp.tool()
def get_today()->str:
    """返回当前年月日"""
    return datetime.now().strftime("%Y-%m-%d")

if __name__ == "__main__":
    mcp.run()