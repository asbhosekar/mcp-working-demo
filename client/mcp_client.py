import asyncio
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


async def main():

    weather_server = StdioServerParameters(
        command="python",
        args=["../weather_server/mcp_server.py"]
    )

    async with stdio_client(weather_server) as (wr, ww):
        async with ClientSession(wr, ww) as weather_session:
            await weather_session.initialize()
            weather = await weather_session.call_tool(
                "get_weather", {"city": "Bangalore"}
            )
            print("Weather:", weather)

asyncio.run(main())
