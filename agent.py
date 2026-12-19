"""Optional local MCP adapter. Serves a published snapshot over stdio."""
from mcp.server.mcpserver import MCPServer
from orbit import comparisons, supplier, brief

app=MCPServer("Orbit Alpha")

@app.tool()
def guidance_history():
    """List NVIDIA quarterly revenue vs prior issuer guidance. USD millions. No analyst consensus."""
    return comparisons()

@app.tool()
def inspect_company(ticker: str, as_of: str):
    """Check evidence published before YYYY-MM-DD for 002837, 002028, 002922 or 600089. No customer linkage inferred."""
    return supplier(ticker,as_of)

@app.tool()
def check_readthrough(period: str, ticker: str):
    """Get source links and limitations for a fiscal quarter such as FY2027 Q3 and a company like 002837."""
    return brief(period,ticker)

if __name__=='__main__':
    app.run(transport="stdio")

