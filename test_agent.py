"""Optional integration check. Requires the official MCP Python package."""
import asyncio
import sys
from pathlib import Path

async def run():
    from mcp import ClientSession,StdioServerParameters
    from mcp.client.stdio import stdio_client
    target=StdioServerParameters(command=sys.executable,args=['-B',str(Path(__file__).with_name('agent.py'))])
    async with stdio_client(target) as (r,w):
        async with ClientSession(r,w) as c:
            await c.initialize()
            tools={t.name for t in (await c.list_tools()).tools}
            assert tools=={'guidance_history','inspect_company','check_readthrough'}
            for name,params,key in [
                ('guidance_history',{},'FY2027 Q3'),
                ('inspect_company',dict(ticker='002837',as_of='2026-11-17'),'22.94'),
                ('check_readthrough',dict(period='FY2027 Q3',ticker='002837'),'115844')]:
                result=await c.call_tool(name,params)
                assert not result.is_error and key in str(result.content),name
                print(name,'OK')

if __name__=='__main__':
    asyncio.run(run())

