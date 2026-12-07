import json, os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from tools import retrieve, calculate_roi
mcp=FastMCP('EnterpriseIQ')
@mcp.tool()
def search_documents(query: str) -> list[dict]:
    """Retrieve relevant excerpts from uploaded company documents with source labels."""
    return retrieve(query,json.loads(Path(os.environ['ENTERPRISEIQ_DOCS']).read_text()))
@mcp.tool()
def roi(cost: float, annual_benefit: float) -> dict:
    """Calculate hypothetical annual return on investment using supplied numbers."""
    return calculate_roi(cost,annual_benefit)
if __name__=='__main__': mcp.run(transport='stdio')
