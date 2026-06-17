import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


MCP_URL = "http://127.0.0.1:8090"


class MCPClient:
    def __init__(self):
        self.session = None

    async def connect(self):
        transport = streamablehttp_client(MCP_URL)
        self.session = await transport.__aenter__()

    async def get_alerts(self, state: str):
        result = await self.session.call_tool(
            "get_alerts",
            {"state": state}
        )
        return result.content[0].text

    async def get_forecast(self, lat: float, lon: float):
        result = await self.session.call_tool(
            "get_forecast",
            {"latitude": lat, "longitude": lon}
        )
        return result.content[0].text

    async def close(self):
        await self.session.__aexit__(None, None, None)